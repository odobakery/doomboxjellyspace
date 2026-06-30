# doomboxjellyspace
Assorted snippets for jellyfin server maintenance 

episodenamer.py
Python script that can rename video files to match the formatting for jellyfin tv shows https://jellyfin.org/docs/general/server/media/shows/ and play nice with metadata fetchers. Made to clean up problems with anime in the library. 
Runs for all files in a directory. Guesses season number based on directory name and allows user input. Sets episode number based on original filenames. Can rename associated .srts or other external video files correctly. Changes will be previewed before execution. 
