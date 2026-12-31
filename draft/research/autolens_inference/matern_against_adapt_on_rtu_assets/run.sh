. "$(dirname "${BASH_SOURCE[0]}")/env.sh"; export DENSE=1
# run <script> <arm> [args]; arm: sine<m>, rtu, rtu_free, rtu_noedge, with @<lens>
run() { s=$1; arm=$2; L=1; [ "$arm" != "${arm%@*}" ] && L=${arm#*@}; b=${arm%@*}; export LENS=$L; unset MATERN SINE HAT FREE NOEDGE; case $b in matern*) x=${b#matern}; export MATERN=${x%_free}; [ "$x" != "${x%_free}" ] && export FREE=1;; hat*) export SINE=${b#hat} HAT=1;; sine*) export SINE=${b#sine};; *free*) export FREE=1;; *noedge*) export NOEDGE=1;; esac
 log="log_${s}_$arm${3:+_$3}"; python "$A/$s.py" "${@:3}" > "$log" 2>&1; grep -E "^(CHECK|CLIMB|STARTS|REF|ACC|TIME|ORDER)|Error" "$log"; }
export -f run
