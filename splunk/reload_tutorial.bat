@echo off
set S="C:\Program Files\Splunk\bin\splunk.exe"
set D=D:\0.study\splunk\data\tutorialdata
echo [1/3] Splunk stop, then EMPTY index main (asks y/n).
%S% stop
%S% clean eventdata -index main
echo [2/3] Splunk start
%S% start
echo [3/3] Load 8 files. Enter Splunk admin user/password when asked.
%S% add oneshot "%D%\www1\access.log" -index main -sourcetype access_combined_wcookie -host www1
%S% add oneshot "%D%\www1\secure.log" -index main -sourcetype secure -host www1
%S% add oneshot "%D%\www2\access.log" -index main -sourcetype access_combined_wcookie -host www2
%S% add oneshot "%D%\www2\secure.log" -index main -sourcetype secure -host www2
%S% add oneshot "%D%\www3\access.log" -index main -sourcetype access_combined_wcookie -host www3
%S% add oneshot "%D%\www3\secure.log" -index main -sourcetype secure -host www3
%S% add oneshot "%D%\mailsv\secure.log" -index main -sourcetype secure -host mailsv
%S% add oneshot "%D%\vendor_sales\vendor_sales.log" -index main -sourcetype vendor_sales -host vendor_sales
echo Done. Wait 1 minute, then search: index=main ^| stats count by host sourcetype
pause
