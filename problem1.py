def get_phone_number(contacts: dict[str, str], search_name: str) -> str:
    if search_name in contacts:
        print(contacts[search_name])
    else:
        print("Topilmadi")
			

contacts = {
    "Ali": "+998901112233",
    "Vali": "+998909998877",
    "Hasan": "+998938889900"
}
search_name = "Vali"
print(get_phone_number(contacts, search_name))
