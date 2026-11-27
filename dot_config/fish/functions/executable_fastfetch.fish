function fastfetch
    set -l socket (find /tmp -maxdepth 1 -type s -name "kitty-ritom-*" 2>/dev/null | head -n 1)
    set -l colors (kitten @ --to unix:$socket get-colors 2>/dev/null)

    set -l dots ""
    for n in 1 2 3 4 5 6 7
        set -l hex (string match -r "^color$n\s+\S+" -- $colors | string replace -r "^color$n\s+" "")
        if test -n "$hex"
            set -l rgb (string replace -a "#" "" -- $hex)
            set dots "$dots\u001b[38;2;"(string sub -s 1 -l 2 -- $rgb)";"(string sub -s 3 -l 2 -- $rgb)";"(string sub -s 5 -l 2 -- $rgb)"m●  "
        end
    end
    set dots "$dots\u001b[0m"

    set -l temp_config (mktemp --suffix=.jsonc)
    cp ~/.config/fastfetch/config.jsonc $temp_config

    sed -i -e "s|\"format\": \"\\\\u001b\[31m●  \\u001b\[32m●  \\u001b\[33m●  \\u001b\[34m●  \\u001b\[35m●  \\u001b\[36m●  \\u001b\[37m●\\\\u001b\[0m\"|\"format\": \"$dots\"|" $temp_config

    command fastfetch --config $temp_config $argv
    set -l result $status
    rm -f $temp_config
    return $result
end
