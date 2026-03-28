from app.models.domain import City


def seed_cities() -> list[City]:
    return [
        City(
            city_id="ahmedabad",
            name_en="Ahmedabad",
            name_local="અમદાવાદ",
            state="Gujarat",
            latitude=23.0225,
            longitude=72.5714,
        ),
        City(
            city_id="bengaluru",
            name_en="Bengaluru",
            name_local="ಬೆಂಗಳೂರು",
            state="Karnataka",
            latitude=12.9716,
            longitude=77.5946,
        ),
        City(
            city_id="delhi",
            name_en="Delhi",
            name_local="दिल्ली",
            state="Delhi",
            latitude=28.6139,
            longitude=77.209,
        ),
        City(
            city_id="hyderabad",
            name_en="Hyderabad",
            name_local="హైదరాబాదు",
            state="Telangana",
            latitude=17.385,
            longitude=78.4867,
        ),
        City(
            city_id="jaipur",
            name_en="Jaipur",
            name_local="जयपुर",
            state="Rajasthan",
            latitude=26.9124,
            longitude=75.7873,
        ),
        City(
            city_id="kolkata",
            name_en="Kolkata",
            name_local="কলকাতা",
            state="West Bengal",
            latitude=22.5726,
            longitude=88.3639,
        ),
        City(
            city_id="mumbai",
            name_en="Mumbai",
            name_local="मुंबई",
            state="Maharashtra",
            latitude=19.076,
            longitude=72.8777,
        ),
        City(
            city_id="varanasi",
            name_en="Varanasi",
            name_local="वाराणसी",
            state="Uttar Pradesh",
            latitude=25.3176,
            longitude=82.9739,
        ),
    ]
