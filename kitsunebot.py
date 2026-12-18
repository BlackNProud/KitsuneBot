# This is the code that handles things during the actual stream.

# Initialization
import requests, sys
print("KitsuneBot v0.7.5")

# Load necessary data from data.txt
with open("data.txt") as file:
    DATA_PARSED = file.read().split("\n")
    print("Data retrieved from data.txt")
    
# Check that the right data was entered.
def check(condition, error_message):
    # Helper function so I don't have a bunch of cluttered if statements.
    if condition:
        print(error_message)
        sys.exit()

# Load the Settings data.
delimiter = "¶"
BOT_TOKEN = DATA_PARSED[3]
CHANNEL_NAME = DATA_PARSED[5]
BOT_NAME = DATA_PARSED[7]
if DATA_PARSED[7] in ["[Paste your bot name here!]", ""]:
    BOT_NAME = "KitsuneBot"
else:
    BOT_NAME = DATA_PARSED[7]
print("Channel info loaded.")
# Check that the Settings data is loaded correctly.
check(DATA_PARSED[3][0:7] != "as_bot_", "Invalid bot token - please make sure you've entered it correctly.")
check(DATA_PARSED[5] == "[Paste your channel name here!]", "It doesn't look like you added your channel name to this; please make sure to do that.")

# Load commands dictionary.
idx = DATA_PARSED.index("%s COMMANDS" % (delimiter)) + 1
diff = 0
COMMANDS = {}
# Check that there won't be any errors loading the dictionary values.
while delimiter not in DATA_PARSED[diff + idx]:
    diff += 1
check(diff % 3 > 0, "Error reading command data.")
# Load the dictionary.
while delimiter not in DATA_PARSED[idx]:
    temp = eval(DATA_PARSED[idx + 2])
    check(temp not in [True, False], "Error reading command data.")  
    if temp:
        COMMANDS.update({DATA_PARSED[idx]: DATA_PARSED[idx + 1]})
    idx += 3
print("Commands dictionary loaded.")
# List of valid variables to use in commands.
VARIABLES = [
    "$user",
    "$userDisplay",
    "$arg["
]
# Other variables.
DEBUG_MODE = False
args = []
event_channels = 5
global_frame = 0
last_message = ""
message_requests = 0
message_latch = 0
second_to_last_message = ""
user = ""
userDisplay = ""

# Helper functions: AltStream API requests translated into Python
# Credit to curlconverter for most of this code.

def parseResponse(text):
    # Converts the variables in a message to their respective values.
    global VARIABLES, user, userDisplay, args

    # Step 1: Split the items into a list, with each variable on a separate line.
    parsed = []
    string = ""
    char = 0
    while char < len(text):
        if text[char] == "$":
            parsed.append(string)
            string = ""
        string += text[char]
        if string in VARIABLES:
            if text[char] == "[":
                # Variable has more information.
                bracket_count = 1
                latch = 0
                while bracket_count > 0:
                    char += 1
                    if char >= len(text):
                        bracket_count = 0
                    string += text[char]
                    if text[char] == "]":
                        bracket_count -= 1
                    if text[char] == "$" and latch == 0:
                        latch = 1
                    if text[char] == "[" and latch == 1:
                        bracket_count += 1
                        latch = 0
                    
                parsed.append(string)
                string = ""
            else:
                # Static variable.
                parsed.append(string)
                string = ""
        char += 1
    parsed.append(string)

    # Step 2: Process each item in the list.
    translated = []
    for item in parsed:
        if item == "" or item[0] != "$":
            # Not a variable. Just return the raw data.
            translated += item
        else:
            # Could be a variable. Start with the static variables.
            if item == "$user":
                translated += user
            elif item == "$userDisplay":
                translated += userDisplay
            elif "[" in item and "]" in item:
                # Likely a bracketed variable.
                start = item.find("[")
                prefix = item[0:start + 1]
                if prefix in VARIABLES and item[len(item) - 1] == "]":
                    # Bracketed variable.
                    content = item[start + 1:len(item) - 1]
                    content = parseResponse(content)
                    result = item
                    if prefix == "$arg[":
                        # Returns an argument from the command.
                        try:
                            content = int(content)
                        except:
                            content = 1
                        if content >= 1 and content <= len(args):
                            result = args[content - 1]
                        elif content > len(args):
                            result = ""
                    translated += result
                else:
                    # Not a bracketed variable. Return the raw text.
                    translated += item
            else:
                # Not a variable. Just return the raw text.
                translated += item
    
    translated = "".join(translated)
    return translated


def postMessage(text):
    # Posts a message from the bot.
    message = parseResponse(text)
    headers = {
        "Authorization": "Bearer " + BOT_TOKEN,
    }
    json_data = {
        "channel": CHANNEL_NAME,
        "message": message,
    }
    response = requests.post("https://altstream.online/api/v2/chat", headers=headers, json=json_data)
    

def getLastMessage():
    # Gets the last message posted. 
    params = {
        "channel": CHANNEL_NAME,
        "limit": "1",
    }
    
    data_packet = requests.get("https://altstream.online/api/chat", params=params).json()
    return data_packet

def checkVariable(raw_data):
    # Any word that starts with $ will be treated like a variable at first.
    word = raw_data[1:]
    if word not in VARIABLES:
        return raw_data
    else:
        # This would check what variable it is; and return the appropriate response.
        return raw_data

# Post an initial message on startup.
postMessage("*%s is online*" % (BOT_NAME))

# Main loop.
try:
    while True:
        # The global_frame variable will be used to periodically swap between methods.
        global_frame += 1
        if global_frame % event_channels == 0:
            # Used to check if any new messages were posted.
            message_requests += 1


            # Grab the most recent message and determine what type it is.
            last_message = getLastMessage()
            message_type = ""
            if last_message == None:
                # Error happened when getting messages. Pass.
                last_message == ""
                message_type = "Error"
            elif len(last_message) == 1:
                # Only a single item in the list. Grab the message contents and what type it is.
                last_message = last_message[0]
                message_type = last_message["type"]
                if message_type == "message" and "stickerUrl" in last_message:
                    # Exception for stickers - otherwise this would crash the code.
                    message_type = "sticker"
            else:
                pass
            
            if last_message != second_to_last_message:
                second_to_last_message = last_message
                message_latch = 0

                if message_type == "message":
                    # Handles simple messages.
                    if "authorUsername" in last_message:
                        user = last_message["authorUsername"]
                    else:
                        user = last_message["author"]
                    userDisplay = last_message["author"]
                    text = last_message["text"]

                    # Post a log if it wasn't the initial startup message.
                    if message_requests > 1:
                        print("New message | %s: \"%s\"" % (userDisplay, text))
                    
                    # Check if the first word is a command.
                    words = last_message["text"].split()
                    args = words[1:] # Will use this later when I figure out arguments.
                    if words[0] in COMMANDS:
                        # Command recognized. For now, print the appropriate response.
                        print("Command %s recognized." % (words[0]))
                        postMessage(COMMANDS[words[0]])
                        print("Command %s run." % (words[0]))
                elif message_type == "shoutout":
                    # Handles shoutouts.
                    last_message = last_message["data"]
                    print("New shoutout | %s shouted out by %s." % (last_message["targetDisplayName"], last_message["shoutedBy"]))                    
                elif message_type == "sticker":
                    # Handles stickers.
                    print("New message (sticker) | %s: \"%s\"" % (last_message["author"], last_message["stickerName"]))
                    pass
            else:
                # Nothing new received yet.
                if message_latch == 0:
                    # For the first time nothing new is detected. If there's anything that needs to be reset, do it here
                    pass
                message_latch = 1
        elif global_frame % event_channels == 1:
            # Reserved for when follow events are implemented.
            pass
        elif global_frame % event_channels == 2:
            # Reserved for any other events I can implement.
            pass
        elif global_frame % event_channels == 3:
            # Reserved for when timers are implemented.
            pass
        else:
            # Can't think of anything else to add yet
            pass
except KeyboardInterrupt:
    postMessage("*%s was disconnected.*" % (BOT_NAME))
    print("KitsuneBot was closed. Have a nice day :3")

# Credits:
# The AltStream team for the public API used
# Curlconverter on GitHub for the curl-to-python converter
# The Requests team for the HTTP requests library
# All other code by me.
# Zero generative AI was used in this, obviously
