# The prompt of the current theme, for bash. Your ~/.bashrc loads this at its end. For zsh see mac/load.zsh.
# Rows with path, git and readings come from mac/draw.js, which runs once per tab.
[[ $- == *i* && -t 1 && $TERM != dumb && $TERM != linux ]] || return 0
(( BASH_VERSINFO[0] >= 5 )) && [[ -z ${_tt_root-} ]] || return 0
_tt_root=$(cd -P -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd) _tt_node=$(type -P node || cat "$_tt_root/node.txt" 2>/dev/null)
[[ -x $_tt_node ]] || { echo "  Terminal Themes needs Node.js, which was not found. Get it from https://nodejs.org"; return 0; }
_tt_own=$PS1 _tt_own2=$PS2 _tt_text= _tt_line= _tt_ink= _tt_log= _tt_in= _tt_out= _tt_void= _tt_art_of= _tt_art_data= _tt_above= _tt_code=0
_tt_id=0 _tt_tries=0 _tt_on=0 _tt_ran=0 _tt_enters=0 _tt_blank=0 _tt_rows=0 _tt_mark=0 _tt_cols=0 _tt_again=0 _tt_boot=; _tt_art=()
[[ ${LC_ALL:-${LC_CTYPE:-${LANG-}}} == *[Uu][Tt][Ff]* ]] || { LC_CTYPE=C.UTF-8; } 2>/dev/null      # without a language setting bash would miscount the signs
export VIRTUAL_ENV_DISABLE_PROMPT=1      # the prompt shows its name itself

theme() {
  if [[ ${1-} == uninstall ]]; then
    "$_tt_node" "$_tt_root/mac/install.js" uninstall || return
    _tt_stop; _tt_restore; _tt_on=-1; bind '"\C-l": clear-screen' 2>/dev/null; bind '"\C-m": accept-line' 2>/dev/null; bind '"\C-j": accept-line' 2>/dev/null; unset -f theme; return
  fi
  "$_tt_node" "$_tt_root/theme.js" "$@" || return
  [[ ${TERM_PROGRAM-} == vscode && ${1-} == @(use|random|back) ]] && _tt_again=2; return 0
}
_tt_restore() { PS1=$_tt_own PS2=$_tt_own2 _tt_art=() _tt_log= _tt_line= _tt_on=0; }
_tt_stop() { [[ -z $_tt_in ]] || exec {_tt_in}<&- {_tt_out}>&-; [[ -z ${_tt_boot-} ]] || kill "$_tt_boot" 2>/dev/null; _tt_in= _tt_out= _tt_boot=; }
_tt_start() {
  local run=setsid; type -P setsid >/dev/null || run=
  _tt_stop
  # On its own, not a child of this shell, so Ctrl+C doesn't reach it and closing a window doesn't ask about it. It ends with this shell.
  # The sleep keeps the pipes there until this shell has taken them over. It is ended after the first answer: sooner, and the helper may not have started yet.
  { coproc _TT_HELPER { ( $run "$_tt_node" "$_tt_root/mac/draw.js" serve $$ bash <&0 2>/dev/null & ); exec sleep 60 </dev/null >/dev/null; }; } 2>/dev/null
  local pid=${_TT_HELPER_PID-}; [[ -n $pid && -n ${_TT_HELPER[0]-} ]] || return 1
  { exec {_tt_in}<&"${_TT_HELPER[0]}" {_tt_out}>&"${_TT_HELPER[1]}"; } 2>/dev/null; disown "$pid" 2>/dev/null; _tt_boot=$pid
  [[ -n $_tt_in && -n $_tt_out ]]
}
# In a process of its own: writing to a helper that is gone would otherwise end this shell
_tt_say() { ( printf '%s\x04' "$1" >&"$_tt_out" ) 2>/dev/null; }
_tt_hear() { IFS=$'\x1f' read -r -t 4 -d $'\x04' -u "$_tt_in" -a _tt_got 2>/dev/null; }

# VS Code: writes the rows above the input itself, then lays the theme's picture over the right side, see-through, and puts the cursor back.
# The picture goes in parts of 4096 signs.
_tt_picture() {
  local d p=
  if [[ $_tt_art_of != "${_tt_art[0]}" ]]; then
    d=$(base64 <"$_tt_root/themes/${_tt_art[0]}/wide.png" | tr -d '\r\n'); while (( ${#d} > 4096 )); do p+="m=1;${d:0:4096}"$'\e\\\e_G'; d=${d:4096}; done; _tt_art_data="${p}m=0;$d"$'\e\\' _tt_art_of=${_tt_art[0]}
  fi
  printf '%s\n\e7\e_Ga=t,f=100,q=2,i=%s,%s%s' "$_tt_above" "${_tt_art[1]}" "$_tt_art_data" "${_tt_art[2]}"
}
# The greeting: text, or "theme \x03 text \x03 text" with the small picture between the two
_tt_greet() {
  local g=$1 a; [[ $g == *$'\x03'*$'\x03'* ]] || { printf '%s' "$g"; return; }
  a=${g%%$'\x03'*} g=${g#*$'\x03'}; printf '%s%s%s' "${g%%$'\x03'*}" "$(base64 <"$_tt_root/themes/$a/small.png" | tr -d '\r\n')" "${g#*$'\x03'}"
}
# A change of git branch: some themes turn their board over or put in a new tape, in less than half a second
_tt_turn() { local f; while IFS= read -r -d $'\x03' f; do printf '%s' "$f"; IFS= read -r -t .045 -d $'\x04' -u "$_tt_in" f 2>/dev/null; done <<<"$1"$'\x03'; return 0; }
_tt_clear() { printf '\e[H\e[2J'; [[ -z ${_tt_art-} ]] || _tt_picture; }
_tt_first() { _tt_code=$?; return $_tt_code; }
_tt_prompt() {
  local ms=0 try us=$'\x1f' now=${EPOCHREALTIME//[!0-9]/} code=$_tt_code; local -a _tt_got
  (( _tt_on >= 0 )) || return 0
  if (( _tt_ran )); then ms=$(( (now - _tt_ran) / 1000 )); else code=0; fi
  if [[ ! -s $_tt_root/current.txt ]]; then (( _tt_on )) && { _tt_restore; _tt_stop; }; _tt_ran=0 _tt_enters=0 _tt_blank=0; return 0; fi
  (( _tt_on )) || { _tt_own=$PS1 _tt_own2=$PS2; }
  printf '%*s\r\e[K' "$COLUMNS" ''      # a new row when the last output did not end with one
  (( _tt_blank && ! _tt_ran && _tt_rows + 1 < LINES )) && printf '\e[%dA\r\e[J' $(( _tt_rows + 1 ))      # Enter on an empty line: the same prompt again, not a second one
  _tt_ran=0 _tt_enters=0 _tt_blank=0 _tt_log=
  for try in 1 2; do
    if [[ -z $_tt_in ]]; then (( _tt_tries++ < 5 )) || break; _tt_start || continue; fi
    (( ++_tt_id ))
    _tt_say "$_tt_id$us$PWD$us$code$us$ms$us${VIRTUAL_ENV-}$us$COLUMNS$us$LINES$us$_tt_again" && while _tt_hear; do
      [[ ${_tt_got[0]} == "$_tt_id" ]] || continue
      [[ -n ${_tt_got[1]} ]] || break 2
      [[ -n ${_tt_got[4]} ]] && { (( _tt_again )) || [[ ${TERMINAL_THEMES_HELLO-} != "${TERM_PROGRAM:-1}" ]]; } && _tt_greet "${_tt_got[4]}"; export TERMINAL_THEMES_HELLO=${TERM_PROGRAM:-1}; _tt_again=0
      _tt_text=${_tt_got[1]} _tt_line=${_tt_got[2]} _tt_ink=${_tt_got[3]} _tt_rows=${_tt_got[5]} _tt_mark=${_tt_got[6]} _tt_cols=$COLUMNS _tt_on=1; _tt_art=("${_tt_got[@]:7:3}")
      [[ -z $_tt_boot ]] || { kill "$_tt_boot" 2>/dev/null; _tt_boot=; }
      [[ -z ${_tt_got[10]-} ]] || _tt_turn "${_tt_got[10]}"
      local title=${PWD//[[:cntrl:]]/?}; printf '\e]0;%s\a' "$title"
      if [[ -n ${_tt_art-} && $_tt_text == *$'\n'* ]]; then _tt_above=${_tt_text%$'\n'*}; _tt_above=${_tt_above//[$'\x01\x02']/}; _tt_text=${_tt_text##*$'\n'}; _tt_picture; fi
      # By name, so nothing in a folder's name is ever run
      if shopt -q promptvars; then PS1='${_tt_text}'; else PS1=${_tt_text//\\/\\\\}; fi; PS2='    '; return 0
    done
    _tt_stop
  done
  _tt_line= _tt_art=() _tt_on=1; PS1='\n\w > '      # the helper did not answer: a plain prompt, never none
}
# Runs at Enter, before the line is taken: prepares the one line of a log (time, then the command) that replaces the prompt.
# Lines whose height is not certain (pasted ones with breaks, tabs, !history) keep their prompt.
_tt_enter() {
  local t=$READLINE_LINE n LC_ALL time; _tt_log=
  [[ ${TERM_PROGRAM-} == vscode && ${t//[[:space:]]/} == clear ]] && _tt_again=1      # the small picture comes back after clear
  (( ++_tt_enters == 1 )) && [[ -n $_tt_line && $COLUMNS == "$_tt_cols" ]] || { _tt_blank=0; return 0; }
  [[ -n ${t//[[:space:]]/} ]] || { [[ -n $t ]] || _tt_blank=1; return 0; }
  [[ $t == *[[:cntrl:]]* || $t == *'!'[!\ =\"]* ]] && return 0
  n=${#t}; LC_ALL=C
  if (( ${#t} != n )); then local -a _tt_got; _tt_say $'width\x1f'"$t" && while _tt_hear; do [[ ${_tt_got[0]} == width ]] && break; done; n=${_tt_got[1]:-0}; (( n )) || return 0; fi
  n=$(( _tt_rows + (_tt_mark + n - 1) / COLUMNS + 1 )); (( n < LINES )) || return 0
  printf -v time '%(%H:%M)T' -1; LC_ALL=
  printf -v _tt_log '\e[%dA\r\e[J%s%s\e[0m\n' "$n" "${_tt_line/$'\x02'/$time}" "${_tt_ink/$'\x02'/$t}"
}
# Shown between Enter and the command: the line above, and the moment the command began
PS0=${PS0-}'${_tt_log}${_tt_void:$((_tt_ran=${EPOCHREALTIME//[!0-9]/})):0}'
if shopt -q promptvars && [[ -z ${BLE_VERSION-} ]]; then
  for _tt_map in emacs vi-insert vi-command; do
    bind -m $_tt_map -x '"\C-x\C-_a": _tt_enter'; bind -m $_tt_map '"\C-x\C-_b": accept-line'
    bind -m $_tt_map '"\C-m": "\C-x\C-_a\C-x\C-_b"'; bind -m $_tt_map '"\C-j": "\C-x\C-_a\C-x\C-_b"'
    [[ ${TERM_PROGRAM-} != vscode ]] || bind -m $_tt_map -x '"\C-l": _tt_clear'
  done 2>/dev/null; unset _tt_map
fi
# First to see how a command ended, last to set the prompt
if (( BASH_VERSINFO[0] > 5 || BASH_VERSINFO[1] >= 1 )); then PROMPT_COMMAND=(_tt_first "${PROMPT_COMMAND[@]}" _tt_prompt)
else PROMPT_COMMAND="_tt_first${PROMPT_COMMAND:+; ${PROMPT_COMMAND%;}}; _tt_prompt"; fi
declare -F command_not_found_handle >/dev/null || command_not_found_handle() { printf '  \e[41;97m command not found \e[0m\n   %s\n' "'$1' is not a command, script or program on this computer." >&2; return 127; }
return 0
