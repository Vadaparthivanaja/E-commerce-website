import smtplib
from email.message import EmailMessage
def send_mail(to,subject,body):
    server=smtplib.SMTP_SSL('smtp.gmail.com',465)
    server.login('vanajavadaparthi@gmail.com','sanp fhfj nzwn giah')
    msg=EmailMessage()
    msg['FROM']='vanajavadaparthi@gmail.com'
    msg['TO']=to
    msg['SUBJECT']=subject
    msg.set_content(body)
    server.send_message(msg)
    server.close()