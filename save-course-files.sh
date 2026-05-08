#!/usr/bin/bash
#  Event Id should be changed by the prep script
EVENTID=OS009353
#  Get the hostname
MCNAME=`hostname -s `
#
#  Check if EVENTID has been changed
#
if [[ ${EVENTID} = "eeeeee" ]]
then 
	echo This script has not been prepared for use
	echo Please run the prep script first
	exit 1
fi
# If the Event Id folder doesn't exist on the remote server, create it
if [ ! -d /mnt/CourseFiles/${EVENTID} ]
  then
	mkdir /mnt/CourseFiles/${EVENTID}
fi
echo "Beginning File Transfer..."
#
# only zip up folders if they are not empty
#
desktopPath=$HOME/Desktop
if [[ -z $(ls -A "${desktopPath}/${MCNAME}" 2>/dev/null) ]]
then
	msg="\t${desktopPath}/${MCNAME} is empty\n\tNothing to transfer"
else
	( cd ${desktopPath}/${MCNAME} && zip -r /mnt/CourseFiles/${EVENTID}/${MCNAME}.zip . )
	msg="\t${MCNAME}.zip uploaded to:\n\t https://arp.stayahead.com/CourseFiles/${EVENTID}"
fi
echo -e "${msg}"
read -p "Press return to continue..."
exit
