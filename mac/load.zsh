# The prompt of the current theme, for zsh. For bash see linux/load.bash. Your ~/.zshrc loads this at its end.
# Rows with path, git and readings come from mac/draw.js, which runs once per tab and keeps them fresh.
[[ -o interactive && -t 1 && $TERM != dumb && $TERM != linux ]] || return 0
typeset -g _tt_root=${${(%):-%x}:A:h:h} _tt_node=${commands[node]:-$(<${${(%):-%x}:A:h:h}/node.txt)}
[[ -x $_tt_node ]] || { print -r -- "  Terminal Themes needs Node.js, which was not found. Get it from https://nodejs.org"; return 0 }
zmodload zsh/datetime zsh/zle zsh/zselect || return 0
autoload -Uz add-zsh-hook add-zle-hook-widget
typeset -g _tt_own=$PROMPT _tt_own_right=$RPROMPT _tt_text= _tt_line= _tt_ink= _tt_time _tt_art_of= _tt_art_data= _tt_in= _tt_out= _tt_us=$'\x1f' _tt_end=$'\x04'
typeset -ga _tt_art; typeset -gi _tt_id=0 _tt_tries=0 _tt_up=0 _tt_on=0 _tt_again=0; typeset -gF _tt_began=0
[[ $OSTYPE == darwin* || ${LC_ALL:-${LC_CTYPE:-$LANG}} == *[Uu][Tt][Ff]* ]] || { LC_CTYPE=C.UTF-8 } 2>/dev/null      # without a language setting zsh would miscount the signs
export VIRTUAL_ENV_DISABLE_PROMPT=1      # the prompt shows its name itself
[[ $OSTYPE != darwin* ]] || (( ${+CLICOLOR} )) || export CLICOLOR=1      # colours in ls

theme() {
  if [[ $1 == uninstall ]]; then
    "$_tt_node" "$_tt_root/mac/install.js" uninstall || return
    add-zsh-hook -d precmd _tt_precmd; add-zsh-hook -d preexec _tt_preexec; _tt_stop; _tt_art=(); PROMPT=$_tt_own RPROMPT=$_tt_own_right; unfunction theme; return
  fi
  "$_tt_node" "$_tt_root/theme.js" "$@" || return
  [[ $TERM_PROGRAM == vscode && $1 == (use|random|back) ]] && _tt_again=2; return 0
}
_tt_stop() {
  [[ -n $_tt_in ]] || return 0
  zle -F $_tt_in 2>/dev/null; exec {_tt_in}<&- {_tt_out}>&-; _tt_in= _tt_out=
}
_tt_start() {
  setopt local_options no_monitor no_notify no_bg_nice
  _tt_stop
  # On its own, no longer a child of this shell, so Ctrl+C doesn't reach it and closing a window doesn't ask about it. It ends with this shell.
  if [[ $OSTYPE == darwin* ]]; then coproc /usr/bin/perl -MPOSIX=setsid -e 'fork and exit; setsid(); exec @ARGV' "$_tt_node" "$_tt_root/mac/draw.js" serve $$ 2>/dev/null
  else coproc { ( ${commands[setsid]} "$_tt_node" "$_tt_root/mac/draw.js" serve $$ <&0 2>/dev/null & ) }; fi; disown 2>/dev/null
  exec {_tt_in}<&p {_tt_out}>&p
  coproc :; disown 2>/dev/null      # lets go of the pipes, so your own coproc still works
  zle -F $_tt_in _tt_fresh
}
_tt_read() { IFS= read -r -t ${1:-2} -d $_tt_end -u $_tt_in REPLY 2>/dev/null }
# Shows a drawn prompt. With prompt_subst on it goes in by name, so nothing in a folder's name is ever run.
_tt_show() {
  _tt_text=$1; [[ -o prompt_bang ]] && _tt_text=${_tt_text//\!/!!}
  if [[ -o prompt_subst ]]; then PROMPT='${_tt_text}'; else PROMPT=$_tt_text; fi; RPROMPT=; PROMPT2='    '
}
# VS Code: lays the theme's picture over the right side, see-through, and puts the cursor back. The picture goes in parts of 4096 signs.
_tt_picture() {
  local d p a=$_tt_art[3]; (( BUFFERLINES > 1 )) && a=${a%%$'\x03'*}; a=${a/$'\x03'/}
  if [[ $_tt_art_of != $_tt_art[1] ]]; then
    d=$(base64 < "$_tt_root/themes/$_tt_art[1]/wide.png" | tr -d '\r\n'); while (( $#d > 4096 )); do p+="m=1;${d[1,4096]}"$'\e\\\e_G'; d=${d[4097,-1]}; done; _tt_art_data="$p"m=0\;$d$'\e\\' _tt_art_of=$_tt_art[1]
  fi
  print -rn -- $'\e7\e_Ga=t,f=100,q=2,i='"$_tt_art[2],$_tt_art_data$a"
}
_tt_ready() { (( $#_tt_art == 3 )) && [[ $CONTEXT == start ]] && _tt_picture; return 0 }
_tt_wipe() { zle .clear-screen; (( $#_tt_art != 3 )) || { zle -R; _tt_picture } }
# A change of git branch: some themes turn their board over or put in a new tape, in less than half a second
_tt_turn() { local f; for f in "${(@ps:\x03:)1}"; do print -rn -- "$f"; zselect -t 4; done; return 0 }
_tt_precmd() {
  local code=$? ms=0 try; local -a f
  if (( _tt_began )); then ms=$(( (EPOCHREALTIME - _tt_began) * 1000 )); ms=${ms%.*}; else code=0; fi; _tt_began=0
  if [[ ! -s $_tt_root/current.txt ]]; then (( _tt_on )) && { PROMPT=$_tt_own RPROMPT=$_tt_own_right; _tt_on=0; _tt_art=(); _tt_stop }; return 0; fi
  for try in 1 2; do
    if [[ -z $_tt_in ]]; then (( _tt_tries++ < 5 )) || break; _tt_start; fi
    (( ++_tt_id ))
    print -rnu $_tt_out -- "$_tt_id$_tt_us$PWD$_tt_us$code$_tt_us$ms$_tt_us$VIRTUAL_ENV$_tt_us$COLUMNS$_tt_us$LINES$_tt_us$_tt_again$_tt_end" 2>/dev/null
    while _tt_read 4; do
      f=("${(@ps:\x1f:)REPLY}"); [[ $f[1] == $_tt_id ]] || continue
      [[ -n $f[2] ]] || break 2
      if [[ -n $f[5] ]] && { (( _tt_again )) || [[ $TERMINAL_THEMES_HELLO != ${TERM_PROGRAM:-1} ]] }; then print -rn -- "$f[5]"; fi; export TERMINAL_THEMES_HELLO=${TERM_PROGRAM:-1}; _tt_again=0
      (( _tt_up )) && print -n '\e[1A'; _tt_up=0
      [[ $OSTYPE == darwin* ]] || print -rn -- $'\e]0;'"${PWD//[[:cntrl:]]/?}"$'\a'      # the title of the tab
      [[ -z $f[9] ]] || _tt_turn "$f[9]"
      _tt_show "$f[2]"; _tt_line=$f[3] _tt_ink=$f[4] _tt_on=1; _tt_art=("${(@)f[6,8]}"); [[ -n $_tt_art[1] ]] || _tt_art=(); return 0
    done
    _tt_stop
  done
  _tt_line= _tt_art=(); _tt_show $'\n%~ > '      # the helper did not answer: a plain prompt, never none
}
_tt_preexec() { [[ $TERM_PROGRAM == vscode && ${1//[[:space:]]/} == clear ]] && _tt_again=1; _tt_began=$EPOCHREALTIME; [[ -n $_tt_line ]] && print -n '\e[0m' }
# New readings while you type
_tt_fresh() {
  local -a f
  if ! _tt_read 1; then [[ $2 == hup || $2 == err ]] && zle -F $1; return 0; fi
  f=("${(@ps:\x1f:)REPLY}"); [[ $f[1] == $_tt_id && -n $f[2] && -n $_tt_line ]] || return 0
  _tt_show "$f[2]"; _tt_art=("${(@)f[6,8]}"); [[ -n $_tt_art[1] ]] || _tt_art=(); zle reset-prompt; (( $#_tt_art != 3 )) || { zle -R; _tt_picture }
}
# After Enter the prompt becomes one line of a log: time, then the command
_tt_finish() {
  [[ -n $_tt_line && -n $_tt_in && $CONTEXT == start ]] || return 0
  print -rnu $_tt_out -- "stop$_tt_end" 2>/dev/null
  if [[ -n ${BUFFER//[[:space:]]/} ]]; then strftime -s _tt_time %H:%M $EPOCHSECONDS; _tt_show "${_tt_line/$'\x01'/$_tt_time}${_tt_ink%%$'\x01'*}"
  else _tt_show ''; _tt_up=1; fi
  zle reset-prompt
}
zle -N _tt_finish; zle -N _tt_ready
[[ $TERM_PROGRAM != vscode ]] || { add-zle-hook-widget line-init _tt_ready; [[ $widgets[clear-screen] != builtin ]] || zle -N clear-screen _tt_wipe }
add-zle-hook-widget line-finish _tt_finish; add-zsh-hook precmd _tt_precmd; add-zsh-hook preexec _tt_preexec
(( ${+functions[TRAPWINCH]} )) || TRAPWINCH() { [[ -n $_tt_out && $_tt_on == 1 ]] && print -rnu $_tt_out -- "size$_tt_us$COLUMNS$_tt_us$LINES$_tt_end" 2>/dev/null; return 0 }
(( ${+functions[command_not_found_handler]} )) || command_not_found_handler() { print -ru2 -- $'  \e[41;97m command not found \e[0m\n   '"'$1' is not a command, script or program on this computer."; return 127 }

[[ -s $_tt_root/current.txt ]] && {
  # Terminal: a theme chosen in another app is taken over by the next tab here
  [[ $TERM_PROGRAM == Apple_Terminal && "$(<$_tt_root/current.txt)" != "$(cat $_tt_root/terminal.txt 2>/dev/null)" ]] && "$_tt_node" "$_tt_root/theme.js" sync
}
return 0
