# dogonline inventory to csv
hi devy made this
\~(^_^)\~

this is a simple tool to gather information about items in your dog online inventory and compile that info.
specifically, item IDs, names, prices, descriptions, and categories.
this only works if you are using a computer.

here are the instructions:

YOU NEED PYTHON TO USE THIS I FORGOT AHHHHHHHHHHHHHHHHH
1. navigate to the green Code button on the Github webpage. Click 'Download ZIP' and extract the folder. 
2. navigate to https://dogonline.net/doghouse
3. right click the page and select 'inspect'*
4. on the top of this new window, there is a bar with 'Elements' selected. we want to navigate to the 'Network' tab.
5. click 'Reload Page'
6. wow!! many files. go to the 'Filter' bar and type in "random." there should only be one result, something along the lines of "randomEvent.current,doghouse...." right click this entry, then navigate to Copy, then Copy Response.
7. paste what you copied into the 'inventory.json' file. (it should start like: [{"result":{"data":{"json":null}}},{"result":{"data":{"json":{"money")... ) make sure you SAVE the file after pasting! (this file can be opened with notepad)
8. double click scrape_inventory_info.py. it should run.
9. check out the results in 'inventory.csv'
10. clear both files before running again

*KEYBOARD SHORTCUT
windows: ctrl+shift+i
mac:command+option+i


if something doesnt work let me know and ill make this a bit more communicative about errors :V
