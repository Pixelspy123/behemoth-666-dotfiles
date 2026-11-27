function pokemonfetch
    set -l pokemon_dir "$HOME/.config/fastfetch/pokemon"
    set -l pokemon (random 1 151)
    fastfetch --logo "$pokemon_dir/$pokemon.png" $argv
end
