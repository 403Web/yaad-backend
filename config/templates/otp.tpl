{% extends 'mail_templated/base.tpl' %}

{% block subject %}
Yaad Authentication
{% endblock %}

{% block html %}
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>یاد | کد تایید</title>

    <style>
        @font-face {
            font-family: 'unixel';
            src: url("{{ font_url }}");
            font-display: swap;
        }

        :root {
            --bg: #d3b49d;
            --ink: #3b1d14;
            --red: #a32a22;
            --paper: #fffaf0;
            --line: #eadcc0;

            box-sizing: border-box;
            padding-top: env(safe-area-inset-top, 0px);
            padding-bottom: env(safe-area-inset-bottom, 0px);
            --d: 1;
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            min-height: 100vh;
            background: var(--bg);
            color: var(--ink);
            font-family: 'unixel', Tahoma, sans-serif;

            display: flex;
            justify-content: center;
            align-items: center;

            direction: rtl;
        }

        .signin-box {
            width: 30%;
            display: flex;
        }

        .container {
            width: 100%;
            border: 2px solid #3b1d14;
            padding: 30px;
            box-shadow: 0 .125rem .25rem rgba(0, 0, 0, .075);
        }

        .logo-wrapper {
            position: relative;
            margin: 24px 0;
        }

        .logo {
            display: flex;
            justify-content: center;
            padding: 0;
        }

        .logo h1 {
            font-size: 2.5rem;
            font-weight: 900;
        }

        .content {
            display: flex;
            flex-direction: column;
            align-items: center;
            text-align: center;
        }

        .greeting {
            font-size: 1.5rem;
            font-weight: 700;
            margin-bottom: 8px;
        }

        .message,
        .code-label {
            font-weight: 700;
        }

        .code-label {
            margin-top: 8px;
        }

        .code {
            font-size: 2rem;
            font-weight: 900;
            letter-spacing: 4px;
        }

        @media (max-width: 991.98px) {
            .signin-box {
                width: 50%;
            }
        }

        @media (max-width: 575.98px) {
            .signin-box {
                width: 80%;
            }
        }
    </style>
</head>
<body>
    <section class="signin-box">
        <div class="container">
            <div class="logo-wrapper">
                <div class="logo">
                    <h1>یاد</h1>
                </div>
            </div>
            <div class="content">
                <span class="greeting">درود!</span>
                <p class="message">
                    مرسی که یاد رو انتخاب کردی xD
                </p>
                <p class="code-label">
                    کد ورودت:
                </p>
                <span class="code">{{ code }}</span>
            </div>
        </div>
    </section>
</body>
</html>
{% endblock %}

{% block text %}
یاد

درود!
مرسی که یاد رو انتخاب کردی xD

کد ورودت:
{{ code }}
{% endblock %}
