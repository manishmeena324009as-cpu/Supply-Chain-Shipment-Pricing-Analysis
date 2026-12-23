USE [SupplyChainDB];  -- Database Name
GO

CREATE TABLE shipments (
    id INT,
    project_code NVARCHAR(50),
    pq NVARCHAR(50),
    po_so NVARCHAR(50),
    asn_dn NVARCHAR(50),
    country NVARCHAR(100),
    managed_by NVARCHAR(100),
    fulfill_via NVARCHAR(50),
    vendor_inco_term NVARCHAR(50),
    shipment_mode NVARCHAR(50),
    pq_first_sent_to_client_date DATETIME NULL,
    po_sent_to_vendor_date DATETIME NULL,
    scheduled_delivery_date DATETIME NULL,
    delivered_to_client_date DATETIME NULL,
    delivery_recorded_date DATETIME NULL,
    product_group NVARCHAR(100),
    sub_classification NVARCHAR(100),
    vendor NVARCHAR(200),
    item_description NVARCHAR(MAX),
    molecule_test_type NVARCHAR(100),
    brand NVARCHAR(100),
    dosage NVARCHAR(50),
    dosage_form NVARCHAR(100),
    unit_of_measure_per_pack INT,
    line_item_quantity INT,
    line_item_value FLOAT,
    pack_price FLOAT,
    unit_price FLOAT,
    manufacturing_site NVARCHAR(200),
    first_line_designation NVARCHAR(50),
    weight_kilograms FLOAT,
    freight_cost_usd FLOAT,
    line_item_insurance_usd FLOAT,
    load_date NVARCHAR(50),
    source_system NVARCHAR(50),
    delivery_delay INT,
    is_on_time INT,
    cost_per_kg FLOAT,
    cost_per_unit FLOAT,
    delivery_year_month NVARCHAR(10)
);
GO

-- Checking if the table is created
SELECT * FROM shipments;