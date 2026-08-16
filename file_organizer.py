import os
import shutil

# Specify the directory to organize
source_directory = './your-directory-path'

# Organize files by extension
for filename in os.listdir(source_directory):
      if os.path.isfile(os.path.join(source_directory, filename)):
                file_extension = filename.split('.')[-1]
                destination_directory = os.path.join(source_directory, file_extension)
                if not os.path.exists(destination_directory):
                              os.makedirs(destination_directory)
                          shutil.move(os.path.join(source_directory, filename), os.path.join(destination_directory, filename))
        
