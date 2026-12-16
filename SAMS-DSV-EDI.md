# How to import dsv orders for SAMS

#### Note: DSV has an issue with imports to WinFashion when the address field of one of the POs. Whichever file it happens to we have to go in and update that to ensure it's under the character limit (character limit to be determined from WinFashion)

1. Go to quila server iSoft\inbox\walmart folder
2. To ensure that the files are DSV and not replenishment check if the file contains "Fedex" string and check of the file has.
    File size will be 10-15 kb for DSV
3. Qualifier is 08 Communication ID rollout and replenishment 925485US00 DSV Q ID 08 925485USSM
4. Rename these files to todays date and samsd. e,g `062426samsd (1).`
5. Log in to Winfashion
6. Click on Edi from menu bar.
7. Go to EDI (850) Purhase Order
8. Select to SamsClub DSV
9. Click on Get Data button
10. Select the EDI files to be processed
    a. Note down any errors
11. Once imported note down how many POs were imported
12. got to sales order and click on the last button >|
13. Note down the last sales order number and input this in the edi spreadsheet in sheet EDI 850
14. Go to sales order and then list all the orders that need to be picked. If this is a second batch use `picked < 1` filter.
    a. Right click on list
    b. Select ship date to and from as today's date
    c. In the first "Cust. like" box type in dsv
    d. Click "get data"
    f. For second batch this list needs to be filtered. Click on filter button
    g. type the following in the query window and click of "picked < 1". now only orders that were not picked in 1st batch will be left.
16. Highlight all orders and click select
17. Go to pick tickets.
18. Click multipick
19. Highlight all orders and click Select.
20. confirm you want to generate pick tickets.
21. In Menu bar go to Utility -> other options -> Pick Carton Assignment
22. PickNo. from and to (either keep it from 2000 to 9999999) or specify the exact pick ticket range.
23. Change Max Qty Per Carton to 25. Leave Weight per piece to 1 (Means 1lb)
24. Click Cart.Assgnt (Pick and Pack)
25. Go back to pick tickets.
26. Double click the first pick ticket and select print
27. Select landscape  & Hide price buttons on the print window
28. Click MultiPrint
25. Select all pick tickets you created in Step 20. Use filter as needed and then click select. Ensure the PDF is created with all pick tickets.
26. Report -> Pick Ticket Register detail
27. Put pick ticket numbers from Step 20 to ensure the register detail is only for these pick tickets
28. Enter pick ticket date as (today's date) and click ok.
29. Select profile SAMSD PK Summary
30. Print to pdf
31. Attach the pick tickets to email and send it to edipid@pidllc.com and pidorders@3plwd.com
32. 
33. Attach both files and send to 3pl (Karen, EdiPid, Sidd)
# When doing second batch.
31. Generate 997 & 855. Rename with .out extension and send it out in isoft/outbox/walmart folder
