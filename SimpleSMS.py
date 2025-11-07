import requests

def send_sms(phone_number, message):
    url = "https://textbelt.com/text"
    payload = {
        "phone": phone_number,
        "message": message,
        "key": "Your_API_Key",
        "sender": "Sent_from_You"
    }

    response = requests.post(url, data=payload)
    if response.status_code == 200:
        print("SMS sent successfully!")
    else:
        print("Failed to send SMS. Error:", response.text)

send_sms("+44xxxxxxxxxx", "This is a Test" )