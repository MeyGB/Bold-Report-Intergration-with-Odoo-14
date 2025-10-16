# Bold-Report-Intergration-with-Odoo-14
Working with odoo 14 the lastest version not sure if it work!!!

**requirements**
1. Bold Report Desktop (.exe)
2. Service IIS (Internet Information Service)
3. Bold Report Account
  

===Step 01===
+ Upload Folder to VSCode
+ Then run command : **sudo systemctl restart odoo**
  
===Step 02===
+ go to odoo application search the name in file __manifest__.py
+ Hit install then wait until finish
+ Go to App **Setting** And you will see Configuration there
  
===Step 03===
+ **Configuration**
  
  . Report Server Url : **http://localhost:63254/reporting/api/site/sitename**
  
  .. Report Service Url : **http://locahost:63254/reporting/reportservice/api/Viewer**
  
  ... Report Token : **Generate Token From Bold Report**

  ===Step 04=== **(Advance Configuration)**
  + **IF YOU WANT OTHER PC CAN ACCESS BOLD REPORT YOU NEED TO ADD NEW IP ADDRESS IN YOUR IIS(INTERNET INFORMATION SERVICES)**
  + For Ip Address you need the physicial device pc that store bold report server
  + Go to cmd on window then hit **ipconfig** then get Ipv4 for add new ip address for bold report
  + Open IIS to add new ip address then restart service IIS


  NOTE : **That will work on your local network addresses!!!**
         **IF you want to access from outside you need a public ip address then you can forward port to be able to access global !!!**
