#!/bin/bash

echo Starting backup checker...
echo Checking files...

count=0

if [ -d "Backup" ]; then
echo "Backup folder already exists"
else
mkdir Backup
echo "Backup folder created"
fi

for file in report.txt database.txt config.txt
do
   if [ -f "$file" ]; then
      echo "$file exists"
      ((count++))
   else
      echo "$file is missing"
   fi
done

echo "Files found: $count"


