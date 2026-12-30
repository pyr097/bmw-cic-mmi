#!/bin/ksh
# CarPlay (CPPlugin) recovery / uninstall script for the BMW CIC HIGH (encoded as the stick's copie_scr.sh).
#
# Removes CarPlay from the CIC:
#   flash /mnt/EFS_RO/Hmi/data/ro/Plugins/CPL
#   alt   /mnt/hbuser/*/ro/Plugins/CPL (if present)
#   HDD   /mnt/hbdebug/cpl
#
# Saves existing CarPlay logs (and sloginfo) to CPLRECOVERY/<n>/ on the stick before removing /mnt/hbdebug/cpl.
# Reboots the CIC once if anything was removed (so it never loops).
# Report goes to the stick: CPLRECOVERY.TXT.
PATH=/bin:/usr/bin:/sbin:/usr/sbin:/opt/bin:/mnt/EFS_RO/opt/bin:/mnt/EFS_RO/bin:/proc/boot
export PATH
umask 022
# The stick: $1. The CIC's script launcher (proc_scriptlauncher) runs a decoded copy of this script from
# /HBpersistence ($0 is no help) and passes the folder it found copie_scr.sh in, the stick's own mount (/mnt/umass...,
# where vdev-medialaunch mounts it). Not a fixed path or a search: with two sticks in, that could be the other one.
USB=$1
if [ -z "$USB" ] || [ ! -f "$USB/copie_scr.sh" ]; then
    # Not the stick's folder: nowhere on a stick to report it, so the CIC's /tmp (until it restarts) and stderr.
    E="NO_STICK (\$1 \"$USB\" has no copie_scr.sh: run by the CIC's script launcher, it is the stick's folder)"
    echo "$E" >>/tmp/cplrecovery_no_stick.txt
    echo "$E" >&2
    exit 79
fi
LOG="$USB/CPLRECOVERY.TXT"
PLUG=/mnt/EFS_RO/Hmi/data/ro/Plugins
CTARGET="$PLUG/CPL"
CDIR=/mnt/hbdebug/cpl
V=/tmp/cpl_dspload

echo "=== CarPlay recovery / uninstall ===" >>"$LOG" || exit 80
exec >>"$LOG" 2>&1
flush() {
    /bin/sync 2>/dev/null
    sync 2>/dev/null
}

# The progress screen, as the installer's (CPL/cplsplash on this stick too). Without it, or when it cannot draw, the
# uninstall goes on as before.
PROGRESS=
FAILED=0
prog() {
    [ -n "$PROGRESS" ] && echo "$*" >"$PROGRESS"
    return 0
}
if [ -f "$USB/CPL/cplsplash" ]; then
    PROGRESS=/tmp/cpl_progress
    prog "2 STARTING"
    if cp "$USB/CPL/cplsplash" /tmp/cplsplash && chmod 755 /tmp/cplsplash; then
        LD_LIBRARY_PATH=/usr/lib:/lib:/lib/dll:/proc/boot:$LD_LIBRARY_PATH /tmp/cplsplash 300 "$USB" "$PROGRESS" remove </dev/null >/dev/null 2>&1 &
        echo "SPLASH_STARTED"
    fi
fi

# Check whether any CarPlay directories exist before modifying anything or writing log backups.
ANY=0
[ -d "$CTARGET" ] && ANY=1
[ -d "$CDIR" ] && ANY=1
for ALT in /mnt/hbuser/*/ro/Plugins; do
    [ -d "$ALT/CPL" ] && ANY=1
done
if [ "$ANY" = 0 ]; then
    echo "NOTHING_TO_REMOVE"
    echo "ALREADY_CLEAN_NO_REBOOT"
    prog "100 CARPLAY IS NOT INSTALLED"
    flush
    exit 0
fi

# Copy dspload to /tmp before removing /mnt/hbdebug/cpl so it can reboot the CIC at the end.
REBOOT_BIN=
for H in "$CDIR/dspload" "$USB/CPL/dspload"; do
    [ -f "$H" ] || continue
    if cp "$H" "$V" && chmod 755 "$V" && "$V" verify "$V" "$H"; then
        REBOOT_BIN="$V"
        echo "REBOOT_HELPER $H"
        break
    fi
    rm -f "$V"
done

# Back up sloginfo and existing CarPlay logs (never MFi keys) before removing /mnt/hbdebug/cpl.
# One mkdir per level: the CIC's mkdir -p fails across /mnt.
save_logs() {
    [ -d "$USB/CPLRECOVERY" ] || mkdir "$USB/CPLRECOVERY" || {
        echo "LOG_BACKUP_NO_DIR (continuing uninstall)"
        return 0
    }
    L=
    for N in 1 2 3 4 5 6 7 8 9 10; do
        [ -d "$USB/CPLRECOVERY/$N" ] && continue
        L="$USB/CPLRECOVERY/$N"
        break
    done
    if [ -z "$L" ] || ! mkdir "$L"; then
        echo "LOG_BACKUP_FULL (continuing uninstall)"
        return 0
    fi
    sloginfo >"$L/slog.txt" 2>&1 && echo "LOG_SLOG -> CPLRECOVERY/${L##*/}/slog.txt" || echo "LOG_SLOG_FAILED"
    if [ -d "$CDIR/logs" ]; then
        for F in "$CDIR"/logs/*; do
            [ -f "$F" ] || continue
            cp "$F" "$L/${F##*/}" && echo "LOG_SAVED ${F##*/}" || echo "LOG_SAVE_FAILED ${F##*/}"
        done
    fi
    flush
}

prog "10 SAVING LOGS"
save_logs

CHANGED=0
FLASH_OK=1
prog "40 REMOVING PLUGIN"

# ---- 1. Plugin on flash (/mnt/EFS_RO/Hmi/data/ro/Plugins/CPL) ----
FCHG=0
for F in "$CTARGET"/* "$CTARGET"/.CPPlugin.*; do
    [ -f "$F" ] && FCHG=1
done
FDIR=0
[ -d "$CTARGET" ] && FDIR=1
if [ "$FCHG" = 1 ] || [ "$FDIR" = 1 ]; then
    flush
    if mount -uw /mnt/EFS_RO || mount -u -w /dev/fs0p3 /mnt/EFS_RO; then
        for F in "$CTARGET"/* "$CTARGET"/.CPPlugin.*; do
            [ -f "$F" ] || continue
            rm -f "$F" && {
                echo "REMOVED $F"
                CHANGED=1
            } || {
                echo "REMOVE_FAILED $F"
                FLASH_OK=0
            }
        done
        if [ "$FLASH_OK" = 1 ] && [ "$FDIR" = 1 ]; then
            rm -Rf "$CTARGET"
            if [ -d "$CTARGET" ]; then
                echo "DIR_LEFT_EMPTY $CTARGET"
            else
                echo "DIR_REMOVED $CTARGET"
            fi
        fi
        flush
        mount -ur /mnt/EFS_RO || mount -u -r /dev/fs0p3 /mnt/EFS_RO
        flush
        if [ "$FLASH_OK" = 1 ]; then
            if [ "$FCHG" = 1 ]; then
                echo "CPL_PLUGIN_REMOVED"
            else
                echo "CPL_PLUGIN_NONE"
            fi
        else
            echo "CPL_PLUGIN_REMOVE_FAILED (HDD files left in place)"
            ls -l "$CTARGET"
        fi
    else
        echo "REMOUNT_RW_FAIL (nothing changed on flash; HDD files left in place)"
        FLASH_OK=0
    fi
else
    echo "CPL_PLUGIN_NONE"
fi

# ---- 2. Alternative HmiMain plugin copies (/mnt/hbuser/*/ro/Plugins/CPL) ----
for ALT in /mnt/hbuser/*/ro/Plugins; do
    [ -d "$ALT/CPL" ] || continue
    AOK=1
    for F in "$ALT/CPL"/* "$ALT/CPL"/.CPPlugin.*; do
        [ -f "$F" ] || continue
        rm -f "$F" && {
            echo "REMOVED $F"
            CHANGED=1
        } || {
            echo "REMOVE_FAILED $F"
            AOK=0
            FAILED=1
        }
    done
    [ "$AOK" = 1 ] || continue
    rm -Rf "$ALT/CPL"
    if [ -d "$ALT/CPL" ]; then
        echo "ALT_DIR_LEFT_EMPTY $ALT/CPL"
    else
        echo "ALT_DIR_REMOVED $ALT/CPL"
    fi
done

# ---- 3. HDD files (/mnt/hbdebug/cpl) ----
prog "70 REMOVING FILES"
if [ "$FLASH_OK" = 1 ] && [ -d "$CDIR" ]; then
    # A running CarPlay is told to stop feeding the DSP, and the DSP link (in RAM, to the patched image in $CDIR) is
    # removed before $CDIR goes: left behind, it would point at nothing, and the DSP's next reboot (a disc, Android
    # Auto) would not find its image until the CIC restarts. Only CarPlay's own link is removed (dspload checks).
    : >/dev/shmem/cpl.live.stop && echo "CPL_LIVE_STOP_ASKED" || echo "CPL_LIVE_STOP_FAILED"
    if [ -n "$REBOOT_BIN" ]; then
        "$REBOOT_BIN" release "$CDIR/dvd_dm642_cpl.bin"
        RC=$?
        [ "$RC" = 0 ] && echo "DSP_LINK_RELEASED" || echo "DSP_LINK_RELEASE_FAILED rc=$RC (gone at the CIC's restart)"
    else
        echo "DSP_LINK_NOT_RELEASED (no dspload; gone at the CIC's restart)"
    fi
    HCHG=0
    for F in "$CDIR"/* "$CDIR"/.[!.]*; do
        if [ -f "$F" ] || [ -d "$F" ] || [ -L "$F" ]; then
            HCHG=1
            break
        fi
    done
    rm -Rf "$CDIR"
    if [ -d "$CDIR" ]; then
        if [ "$HCHG" = 1 ]; then
            echo "HDD_DIR_REMOVE_FAILED $CDIR"
            FAILED=1
            ls -lR "$CDIR"
        else
            echo "HDD_DIR_LEFT_EMPTY $CDIR"
        fi
    else
        echo "HDD_DIR_REMOVED $CDIR"
        [ "$HCHG" = 1 ] && CHANGED=1
    fi
elif [ ! -d "$CDIR" ]; then
    echo "CPL_HDD_NONE"
fi

ls -l "$PLUG" /mnt/hbdebug
prog "95 FINISHING"
flush

[ "$FLASH_OK" = 1 ] || FAILED=1
if [ "$FAILED" = 1 ]; then
    prog "ERR CARPLAY NOT REMOVED - SEE CPLRECOVERY.TXT"
    [ "$CHANGED" = 1 ] && [ -n "$PROGRESS" ] && sleep 5      # time to read it before the restart
elif [ "$CHANGED" = 1 ] && [ -z "$REBOOT_BIN" ]; then
    prog "100 RESTART CIC: HOLD VOLUME KNOB 25 S"
elif [ "$CHANGED" = 1 ]; then
    prog "100 DONE - RESTARTING CIC"
else
    prog "100 NOTHING TO REMOVE"
fi
if [ "$CHANGED" = 1 ]; then
    if [ -n "$REBOOT_BIN" ]; then
        echo "REMOVED_REBOOTING"
        flush
        "$REBOOT_BIN" sysreboot
    else
        echo "REMOVED_NO_REBOOT_HELPER (restart the CIC manually: hold volume knob 25 s)"
    fi
else
    echo "NOTHING_CHANGED_NO_REBOOT"
fi
rm -f "$V"
flush
exit 0
