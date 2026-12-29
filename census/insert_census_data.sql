CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

CREATE TABLE IF NOT EXISTS dev.census_districts (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    "CDUID" VARCHAR(4) NOT NULL UNIQUE,
    "CDNAME" VARCHAR(255) NOT NULL,
    population_2021 INT,
    land_area_sqkm NUMERIC(10, 2), 
    pop_density_per_sqkm NUMERIC(10, 2)
);

-- Population data inserts
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3501', 'Stormont, Dundas and Glengarry, United counties (UC)', 114637, 3308.85, 34.6);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3502', 'Prescott and Russell, United counties (UC)', 95639, 2004.27, 47.7);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3506', 'Ottawa, Census division (CDR)', 1017449, 2788.2, 364.9);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3507', 'Leeds and Grenville, United counties (UC)', 104070, 3355.61, 31.0);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3509', 'Lanark, County (CTY)', 75760, 2986.71, 25.4);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3510', 'Frontenac, County (CTY)', 161780, 3725.82, 43.4);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3511', 'Lennox and Addington, County (CTY)', 45182, 2792.72, 16.2);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3512', 'Hastings, County (CTY)', 145746, 6013.35, 24.2);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3513', 'Prince Edward, Census division (CDR)', 25704, 1052.61, 24.4);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3514', 'Northumberland, County (CTY)', 89365, 1907.4, 46.9);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3515', 'Peterborough, County (CTY)', 147681, 3779.47, 39.1);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3516', 'Kawartha Lakes, Census division (CDR)', 79247, 3033.66, 26.1);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3518', 'Durham, Regional municipality (RM)', 696992, 2521.11, 276.5);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3519', 'York, Regional municipality (RM)', 1173334, 1758.27, 667.3);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3520', 'Toronto, Census division (CDR)', 2794356, 631.1, 4427.8);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3521', 'Peel, Regional municipality (RM)', 1451022, 1247.45, 1163.2);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3522', 'Dufferin, County (CTY)', 66257, 1486.77, 44.6);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3523', 'Wellington, County (CTY)', 241026, 2665.36, 90.4);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3524', 'Halton, Regional municipality (RM)', 596637, 965.71, 617.8);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3525', 'Hamilton, Census division (CDR)', 569353, 1118.31, 509.1);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3526', 'Niagara, Regional municipality (RM)', 477941, 1852.82, 258.0);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3528', 'Haldimand-Norfolk, Census division (CDR)', 116872, 2883.8, 40.5);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3529', 'Brant, Census division (CDR)', 144771, 1094.1, 132.3);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3530', 'Waterloo, Regional municipality (RM)', 587165, 1370.07, 428.6);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3531', 'Perth, County (CTY)', 81565, 2218.24, 36.8);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3532', 'Oxford, County (CTY)', 121781, 2038.18, 59.7);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3534', 'Elgin, County (CTY)', 94752, 1878.57, 50.4);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3536', 'Chatham-Kent, Census division (CDR)', 104316, 2464.53, 42.3);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3537', 'Essex, County (CTY)', 422860, 1844.21, 229.3);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3538', 'Lambton, County (CTY)', 128154, 2999.93, 42.7);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3539', 'Middlesex, County (CTY)', 500563, 3317.76, 150.9);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3540', 'Huron, County (CTY)', 61366, 3398.28, 18.1);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3541', 'Bruce, County (CTY)', 73396, 4076.22, 18.0);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3542', 'Grey, County (CTY)', 100905, 4497.93, 22.4);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3543', 'Simcoe, County (CTY)', 533169, 4818.93, 110.6);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3544', 'Muskoka, District municipality (DM)', 66674, 3839.47, 17.4);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3546', 'Haliburton, County (CTY)', 20571, 4009.47, 5.1);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3547', 'Renfrew, County (CTY)', 106365, 7357.94, 14.5);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3548', 'Nipissing, District (DIS)', 84716, 16986.2, 5.0);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3549', 'Parry Sound, District (DIS)', 46909, 9113.92, 5.1);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3551', 'Manitoulin, District (DIS)', 13935, 3073.54, 4.5);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3552', 'Sudbury, District (DIS)', 22368, 39896.79, 0.6);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3553', 'Greater Sudbury / Grand Sudbury, Census division (CDR)', 166128, 3196.85, 52.0);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3554', 'Timiskaming, District (DIS)', 31424, 13247.4, 2.4);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3556', 'Cochrane, District (DIS)', 77963, 139784.03, 0.6);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3557', 'Algoma, District (DIS)', 113777, 48281.36, 2.4);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3558', 'Thunder Bay, District (DIS)', 146862, 102895.48, 1.4);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3559', 'Rainy River, District (DIS)', 19437, 15400.95, 1.3);
INSERT INTO dev.census_districts ("CDUID", "CDNAME", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('3560', 'Kenora, District (DIS)', 66000, 395432.07, 0.2);
