
INSERT INTO public.dim_city (city, longitude, latitude)
VALUES
    ('RABAT', -6.83, 34.01),
    ('CASABLANCA', -7.58, 33.57),
    ('MARRAKECH', -7.98, 31.62)
ON CONFLICT (city) DO NOTHING;
