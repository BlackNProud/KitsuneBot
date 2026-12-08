# This is the code that handles things during the actual stream.

# Initialization
import requests, sys
print("KitsuneBot v1.0.0")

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
check(DATA_PARSED[3][0:7] != "as_bot_", "Invalid bot token - please make sure you've entered it correctly.")
check(DATA_PARSED[5] == "[Paste your channel name here!]", "It doesn't look like you added your channel name to this; please make sure to do that.")
check(len(DATA_PARSED) % 2 == 0, "Error reading command data. (Make sure you have each individual command name and response on a separate line!)")

BOT_TOKEN = DATA_PARSED[3]
CHANNEL_NAME = DATA_PARSED[5]
BOT_NAME = DATA_PARSED[7]
if DATA_PARSED[7] in ["[Paste your bot name here!]", ""]:
    BOT_NAME = CHANNEL_NAME
else:
    BOT_NAME = DATA_PARSED[7]
print("Channel info loaded.")

# Load commands dictionary.
idx = 10
delimiter = "¶"
COMMANDS = {}
while DATA_PARSED[idx] != delimiter:
    COMMANDS.update({DATA_PARSED[idx]:DATA_PARSED[idx + 1]})
    idx += 2
print("Commands list loaded.")

sys.exit()

# Other variables.
global_frame = 0
last_message = ""
second_to_last_message = ""
message_requests = 0
message_latch = 0

# Helper functions: AltStream API requests translated into Python
# Credit to curlconverter for most of this code.
def postMessage(text):
    # Posts a message from the bot.
    headers = {
        "Authorization": "Bearer " + BOT_TOKEN,
    }
    json_data = {
        "channel": CHANNEL_NAME,
        "message": text,
    }
    response = requests.post("https://altstream.online/api/v2/chat", headers=headers, json=json_data)
    

def getLastMessage():
    # Gets the last message posted. 
    params = {
        "channel": CHANNEL_NAME,
        "limit": "1",
    }
    
    data_packet = requests.get("https://altstream.online/api/chat", params=params).json()[0]
    return data_packet

# Post an initial message on startup.
postMessage("*%s is online*" % (BOT_NAME))

# Main loop.
try:
    while True:
        # The global_frame variable will be used to periodically swap between methods.
        global_frame += 1
        if global_frame % 3 == 0:
            # Used to check if any new messages were posted.
            message_requests += 1
            second_to_last_message = last_message
            last_message = getLastMessage()
            if last_message != second_to_last_message:
                # New message received.
                message_latch = 0
                print("Message %s retrieved: \"%s\"" % (last_message["id"], last_message["text"]))

                # Check if the first word is a command.
                words = last_message["text"].split()
                args = words[1:] # Will use this later when I figure out arguments.
                if words[0] in COMMANDS:
                    print("Command %s recognized." % (words[0]))
                    postMessage(COMMANDS[words[0]])
                    print("Command %s run." % (words[0]))
            else:
                # Nothing new received yet.
                if message_latch == 0:
                    print("Awaiting new messages...")
                message_latch = 1
        elif global_frame % 3 == 1:
            # Reserved for when timers are implemented.
            pass
        else:
            # If I can figure out events, they'll go here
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
