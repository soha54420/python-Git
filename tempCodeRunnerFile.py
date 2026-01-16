def get_phone(country,area,first,last):
    return f"+{country} ({area}) {first}-{last}"

phone_num = get_phone(area=555, country= 1, first= 123 , last= 4567 )
print(phone_num)