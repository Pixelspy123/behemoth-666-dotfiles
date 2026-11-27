function music-dl
    if test (count $argv) -eq 0
        echo "Usage: music-dl <Spotify/YouTube URL>"
        return 1
    end

    set url $argv[1]

    if string match -rq 'spotify\.com' -- $url
        echo "🎵 Spotify detected → spotdl"
        spotdl $url
    else if string match -rq '(youtube\.com|youtu\.be|music\.youtube\.com)' -- $url
        echo "▶️ YouTube detected → yt-dlp"
        yt-dlp $url
    else
        echo "❌ Unsupported URL"
        echo "Supported: Spotify, YouTube, YouTube Music"
        return 1
    end
end
