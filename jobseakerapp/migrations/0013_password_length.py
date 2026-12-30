from django.db import migrations, models

class Migration(migrations.Migration):
    dependencies = [("jobseakerapp", "0012_alter_survey_option1_alter_survey_option10_and_more")]
    operations = [migrations.AlterField(model_name="user", name="user_password", field=models.CharField(max_length=128))]
