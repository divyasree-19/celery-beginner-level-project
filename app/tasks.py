from app.celery_app import celery_app
import time

@celery_app.task(bind=True)
def send_email(self,email:str):
    print(f"sending email to {email}")
    time.sleep(5)
    print("emaail sented")
    return{"status":"sent",
           "email":"email"}

#.task??
# module_path.function_name ->
# app.tasks.send_email
# so in log it will be showing like this
#  eg: app.tasks.send_email[d82f3149-434f-4c4f-9287-8fa70ee3aee2] received
# if u want a custume name => @celery_app.task(name="email.send", bind=True)
