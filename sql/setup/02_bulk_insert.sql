BULK INSERT shipments
FROM 'F:\Supply_Chain_Shipment\data\clean_data.csv'
WITH (
    FIRSTROW = 2,                
    FIELDTERMINATOR = ',',       
    ROWTERMINATOR = '\n',        
    TABLOCK,                     
    FORMAT = 'CSV',              
    CODEPAGE = '65001'          
);
GO

-- Checking the entered rows
SELECT COUNT(*) AS TotalRecords FROM shipments;

-- Quick test
SELECT TOP 5 * FROM shipments;