# KitsuneBot
A Python-powered system to enable posting with an AltStream bot token!
While definitely not the best solution, this provides a stable connection to Altstream, with the ability to send and receive messages via curl requests.

# Current Features
- Ability to detect and respond to simple text commands
- Low memory & stable connection; this can easily run in the background without using up your memory

## Requirements
- [Python 3.14](https://www.python.org/downloads/) or newer
- The following Python libraries:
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
Below is a list of the libraries needed, the commands to install them, and an installation guide for each, just in case:

| Library | Command | Installation Guide |
| --- | --- | --- |
| `requests` | `$ python -m pip install requests` | [Installation of Requests](https://requests.readthedocs.io/en/latest/user/install/#install) |
If you've done everything right, you should be good to go!
3. Set up your channel data.
KitsuneBot should come with the following 2 files:
- `kitsunebot.py` - this program activates the bot itself.
- `data.txt` - this stores the bot data, and you'll need to modify this in order for the bot to post. (It's pretty self-explanatory.)
You only need to worry about modifying `data.txt` - you'll need to update this with your channel info.

(In the future, there will be a dedicated `kitsuneinterface.py` program to do this more easily, but for now, you'll have to edit the text file directly.)

You'll want to add the following information to it:
1. Your AltStream bot token. If you haven't made one already, you'll want to to this. Log into Altstream, then go to Settings > Channel Bots, and generate a new bot token. Paste this on the line underneath "BOT TOKEN".
2. Your channel name. Paste this on the line underneath "CHANNEL NAME".
3. Your chatbot's name, if you have one. Paste this on the line under "BOT NAME".
4. Any chat commands. These should be written with the command name on one line, and the command response on a separate line. An example command is provided to show how to do this. (It should be noted that these don't support arguments/variables yet.)

Once you have everything ported over, you're good to go!

## Running The Bot
Before starting your stream, open `kitsunebot.py` and run it. If everything was set up right: the following things should happen:
- A few messages should get printed to the Python shell confirming data was loaded.
- A "`(bot name)` is online" message should be posted to your AltStream.
- Text saying "`Message received`" should appear in the shell, followed by "`Awaiting new messages...`"
If all of the above don't happen, double-check that you set up everything correctly.

While the bot is active, it should output to the shell every time it detects a new message, with the message ID shown for debug purposes.
If a text command was detected, this will be reflected in the shell output too.

## Closing The Bot
Currently, the smoothest way to close a KitsuneBot session is via KeyboardInterrupt (Ctrl+C). When executed, both the bot and the shell will post a disconnect message, without any error text showing up.

# Version History + What's New
- v0.6.0:
    - Can now reliably distinguish between messages, stickers, and shoutouts.
    - Started implementing code to add in dynamic variables and events.
    - Fixed a lot of bugs causing the system to crash.
- v0.5.0: Initial beta release. Can process incoming messages, and can output responses for simple text commands.

# Credits
- The AltStream team for the public API used
- Curlconverter on GitHub for the curl-to-python converter
- The Requests team for the HTTP requests library
- All other code by me.
- Zero generative AI was used in this, obviously
