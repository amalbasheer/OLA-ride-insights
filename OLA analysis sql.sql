DROP TABLE OLA;
-- Created database OLA now creating the table
CREATE TABLE OLA (Date TIMESTAMP,Time TIME,Booking_ID	VARCHAR,Booking_Status	TEXT,
                  Customer_ID	VARCHAR,Vehicle_Type	TEXT,Pickup_Location TEXT,
				  Drop_Location	TEXT,V_TAT INTEGER,C_TAT INTEGER,Canceled_Rides_by_Customer	TEXT,
				  Canceled_Rides_by_Driver TEXT,Incomplete_Rides TEXT,Incomplete_Rides_Reason TEXT,
				  Booking_Value	INTEGER,Payment_Method VARCHAR,Ride_Distance INTEGER,
				  Driver_Ratings DECIMAL,Customer_Rating DECIMAL,Vehicle_Images TEXT);

-- Exporting values to the table
COPY OLA (Date,Time,Booking_ID,Booking_Status,Customer_ID,Vehicle_Type,Pickup_Location,Drop_Location,
          V_TAT,C_TAT,Canceled_Rides_by_Customer,Canceled_Rides_by_Driver,Incomplete_Rides,
		  Incomplete_Rides_Reason,Booking_Value,Payment_Method,Ride_Distance,Driver_Ratings,
		  Customer_Rating,Vehicle_Images)
FROM 'C:/Program Files/PostgreSQL/17/data/DATASETS/Cleaned_OLA_data.csv'
WITH (FORMAT CSV, DELIMITER ',' ,HEADER);

--Retrieve data
SELECT * FROM OLA;
-- updating date column from timestamp to date only
ALTER TABLE OLA
ALTER COLUMN DATE TYPE DATE
USING DATE::DATE;

--ANALYSIS
--retrieve all successful booking:
SELECT *FROM OLA
WHERE BOOKING_STATUS = 'Success';
--63967 successful booking

--average ride distance for each vehicle type
SELECT VEHICLE_TYPE, ROUND(AVG(RIDE_DISTANCE),2) AS AVERAGE_RIDE_DISTANCE
FROM OLA
GROUP BY 1;
--7 vehicle type - most average ride diatance being 15 to 16 km as auto goes upto 6km

--total number of canceled ride by customers
SELECT COUNT(CANCELED_RIDES_BY_DRIVER) AS TOTAL_NUMBER_OF_CANCELED_RIDES_BY_CUSTOMER
FROM OLA
WHERE CANCELED_RIDES_BY_DRIVER = 'Canceled_by_customer';
--OR
SELECT COUNT(CANCELED_RIDES_BY_CUSTOMER) FROM OLA
WHERE CANCELED_RIDES_BY_CUSTOMER not in('Not_Canceled','Other_issue','Canceled_by_driver','Incomplete');
--OR
SELECT COUNT(BOOKING_STATUS) AS TOTAL_NUMBER_OF_CANCELED_RIDES_BY_CUSTOMER
FROM OLA
WHERE BOOKING_STATUS='Canceled by Customer';
--10499 canceled rides by customer

--list top 5 customers who booked most number of rides
SELECT CUSTOMER_ID FROM
(SELECT CUSTOMER_ID,DENSE_RANK()OVER (ORDER BY COUNT(CUSTOMER_ID) DESC) AS RN
FROM OLA
GROUP BY 1)
WHERE RN<=2;

--number of rides canceled by driver due to personal and car related issues
SELECT COUNT(CANCELED_RIDES_BY_DRIVER) AS NUMBER_OF_RIDES_CANCELED_BY_DRIVER_DUE_TO_PERSONAL_CAR_RELATED_ISSUES
FROM OLA
WHERE CANCELED_RIDES_BY_DRIVER ='Personal & Car related issue';
--6542 rides are canceled by driver due to personal and car related issues

--max and min rating for prime sedan drivers
SELECT VEHICLE_TYPE,MAX(DRIVER_RATINGS) AS MAX_DRIVER_RATING,MIN(DRIVER_RATINGS) AS MIN_DRIVER_RATING
FROM OLA
WHERE VEHICLE_TYPE ='Prime Sedan'
GROUP BY 1;
--maximum driver rating is 5 and minimum rating is 3 for prime sedan vehicle type

--rides paid using upi
SELECT*FROM OLA
WHERE PAYMENT_METHOD='UPI';
--25881 rides are paid using upi method

--average customer rating by vehicle type
SELECT VEHICLE_TYPE,ROUND(AVG(CUSTOMER_RATING),2) AS AVERAGE_CUSTOMER_RATING
FROM OLA
GROUP BY 1;
--almost all type customer rating is nearly 4

--total booking value of rides booking completed successfully
SELECT SUM(BOOKING_VALUE) AS TOTAL_BOOKING_VALUE
FROM OLA
WHERE BOOKING_STATUS='Success';
-- 3cr50lakh value for successfully booked rides

--total booking value of rides completed successfully
SELECT SUM(BOOKING_VALUE) AS TOTAL_BOOKING_VALUE
FROM OLA
WHERE INCOMPLETE_RIDES='No';
--3cr28lakh value for completed rides

--incomplete rides with reason
SELECT*FROM OLA
WHERE INCOMPLETE_RIDES='Yes';
--3926 rides are incompleted due to various reasons which are not canceled rides

