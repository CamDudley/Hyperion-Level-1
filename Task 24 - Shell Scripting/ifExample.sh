#!/bin/bash

# Check if a folder called new_folder exists
if [ -d "new_folder" ]; then
    # If it exists, create a folder called if_folder
    mkdir if_folder
    echo "The folder 'new_folder' exists, so I created 'if_folder'."
else
    # If it doesn't exist, print a message saying it doesn't exist
    echo "The folder 'new_folder' doesn't exist."
fi

# Check if the folder if_folder exists
if [ -d "if_folder" ]; then
    # If if_folder exists, create a folder called hyperionDev
    mkdir hyperionDev
    echo "The folder 'if_folder' exists, so I created 'hyperionDev'."
else
    # If if_folder doesn't exist, create a folder called new-projects
    mkdir new-projects
    echo "The folder 'if_folder' doesn't exist, so I created 'new-projects'."
fi