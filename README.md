# KitsuneBot
A Python-powered system to enable posting with an AltStream bot token!
While definitely not the best solution, this provides a stable connection to Altstream, with the ability to send and receive messages via curl requests.

# Current Features
- Ability to detect and respond to simple text commands
- Low memory & stable connection; this can easily run in the background without using up your memory

## Requirements
- [Python 3.14](https://www.python.org/downloads/) or newer
- The following Python libraries:
    - [`pygame`](https://pypi.org/project/pygame/) 
    - [`pyperclip`](https://pypi.org/project/pyperclip/)
    - [`requests`](https://requests.readthedocs.io/en/latest/)

## Setup
You'll need to do the following in order to run this:
1. Install Python 3. This will vary depending on what operating system you use, but you can find a guide to the installation procedure at one of the following links:

| Operating System | Pre-installed? | Download Guide |
| --- | --- | --- |
| Windows | No | [Using Python on Windows](https://docs.python.org/3/using/windows.html) |
| macOS | No | [Using Python on macOS](https://docs.python.org/3/using/mac.html) |
| Linux | Yes | [Using Python on Unix platforms](https://docs.python.org/3/using/unix.html#on-linux) |
2. Install the external Python libraries needed. Start by opening up your operating system's terminal app (Windows Terminal on Windows, Terminal on macOS/Linux). Then for each library, paste in the installation command needed, and it should start installing.
Below is a list of the libraries needed, the purposes behind each one, and an installation guide for each, just in case:

| Library | Purpose | Installation Guide |
| --- | --- | --- |
| `pygame` | Rendering the graphics in the interface | [Pygame • PyPI](https://pypi.org/project/pygame/) |
| `pyperclip` | Enabling copy-paste functionality | [Pyperclip • PyPI](https://pypi.org/project/pyperclip/) |
| `requests` | Handling the connection to AltStream | [Installation of Requests](https://requests.readthedocs.io/en/latest/user/install/#install) |

If you've done everything right, you should be good to go!

## Setting Up Channel Info.
KitsuneBot should come with the following 3 files:
- `kitsunebot.py` - this program activates the bot itself.
- `kitsuneinterface.py` - this program is used to edit the bot data; it's fairly easy to use.
- `data.txt` - this stores the bot data. (You don't need to modify this, any data modification is done through the second program.

Launch `kitsuneinterface.py` - this should open a graphics-based window, which should let you edit your channel data.
### Channel Info
If you head over to the Settings tab, you should see a few settings you'll want to edit. Clicking on the text boxes should bring up an interface allowing you to edit the text. You'll want to edit the following:
- Bot Token - if you don't have an existing bot token from AltStream, you'll need to make one (this can easily be done in AltStream settings, under Channel Bots). Paste this into the program.
- Username - this needs to be your channel username, *not* your display name.
- Bot Name (optional) - this is used so your bot name can appear in the chatbot's messages. (If left blank, it will simply output "KitsuneBot" in the bot's messages.)
### Commands
The Commands tab will let you add commands to the bot.
- Adding Commands: Click the "New Command" button at the bottom, and it should prompt you to type in a new command name. Once that's done, it'll add it to the bottom of the commands list, with a default response.
- Editing Commands: Clicking on the text box for the name or response will let you edit either one.
- Toggling Comands: Got a command you don't want to use now, but want to save? The first checkbox (currently a red/green square, as a placeholder) will let you toggle the command to be active or inactive.
- Deleting commands: The delete button to the far right of every command (currently a gray square as a placeholder) will let you get rid of commands permanently.

Once you have everything ported over, you're good to go!

## Running The Bot
Before starting your stream, open `kitsunebot.py` and run it. If everything was set up right: the following things should happen:
- A few messages should get printed to the Python shell confirming data was loaded.
- A "`(bot name)` is online" message should be posted to your AltStream.
If all of the above don't happen, double-check that you set up everything correctly.

While the bot is active, it should output to the shell every time one of the following is sent:
- A new message (if a command is run, it will reflect that in the shell output too)
- A new sticker
- A new shoutout

## Closing The Bot
Currently, the smoothest way to close a KitsuneBot session is via KeyboardInterrupt (Ctrl+C). When executed, both the bot and the shell will post a disconnect message, without any error text showing up.

# Version History + What's New

- v0.7.6 (beta): Emergency bugfix.
- v0.7.5 (beta):
    - Interface now looks way more polished
    - Variables have been added! Currently the following ones are fully functional:
        - `$user` - outputs the username of whoever ran the command.
        - `$userDisplay` - same as above, but outputs the display name.
        - `$arg[#]` - for using command arguments. "#" pertains to the specific argument number in the command.
    - You can now scroll through the list of commands with the scroll wheel if it overflows.
- v0.7.0 (beta):
    - Added the Pygame interface! It's now possible to manage commands and settings in a much more user-friendly interface. (Graphics are a placeholder currently)
    - Changed the formatting of the data file to support more data types.
    - Small bug fixes and tweaks.
- v0.6.0 (beta):
    - Can now reliably distinguish between messages, stickers, and shoutouts.
    - Started implementing code to add in dynamic variables and events.
    - Fixed a lot of bugs causing the system to crash.
- v0.5.0 (beta): Initial beta release. Can process incoming messages, and can output responses for simple text commands.

# Credits
- The AltStream team for the public API used
- Curlconverter on GitHub for the curl-to-python converter
- rasql for the pygame text input tutorial (heavily modified)
- The respective teams behind the pygame, pyperclip, and requests libraries
- All other code by me.
- Zero generative AI was used in this, obviously
