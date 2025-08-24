

from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail  

class SensorData(models.Model):
    co2_level = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"CO2 Reading: {self.co2_level} ppm at {self.timestamp}"

@receiver(post_save, sender=SensorData)
def send_alert_email(sender, instance, created, **kwargs):
    if created and instance.co2_level > 1000:
        subject = 'High CO2 Alert'
        message = f'High CO2 level detected!\nCO2: {instance.co2_level} ppm\nTimestamp: {instance.timestamp}'
        from_email = 'noreply@example.com'
        recipient_list = ['fireemergencyservicesuganda@gmail.com']
        send_mail(subject, message, from_email, recipient_list)
 

        
        

          
