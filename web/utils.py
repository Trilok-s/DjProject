from django.conf import settings
from django.core.mail import send_mail

def send_email_client():
    subject = 'this is django email'
    message = 'your registration successfully'
    from_email = settings.EMAIL_HOST_USER
    recipient_list = ['alok014jan@gmail.com','thkur33215@gmail.com']
    send_mail(subject,message,from_email,recipient_list)