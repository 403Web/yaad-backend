{% extends 'mail_templated/base.tpl' %}

{% block html %}
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>auth</title>
</head>
<body>
    <p>{{ code }}</p>
</body>
</html>
{% endblock %}

{% block text %}
{{ code }}
{% endblock %}
