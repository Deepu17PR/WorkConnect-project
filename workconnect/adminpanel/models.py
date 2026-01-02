from django.db import models

# -------------------------
# WORKER MODEL
# -------------------------
class Worker(models.Model):
    name = models.CharField(max_length=100)
    skill = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)

    def _str_(self):
        return self.name


# -------------------------
# CLIENT MODEL
# -------------------------
class Client(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)

    def _str_(self):
        return self.name

# -------------------------
# JOB MODEL
# Each client can post many jobs
# -------------------------
class Job(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.CharField(max_length=50)
    skill_required = models.CharField(max_length=100)

    def _str_(self):
        return self.title
    


    # models.py
# class Application(models.Model):
#     job = models.ForeignKey(Job, on_delete=models.CASCADE)
#     worker = models.ForeignKey(Worker, on_delete=models.CASCADE)
#     status = models.CharField(
#         max_length=20,
#         choices=[
#             ('pending', 'Pending'),
#             ('accepted', 'Accepted'),
#             ('rejected', 'Rejected')
#         ],
#         default='pending'
#     )
#     applied_at = models.DateTimeField(auto_now_add=True)