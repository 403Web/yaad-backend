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
</head>

<body dir="rtl" style="
    margin: 0;
    padding: 30px 12px;
    background-color: #d3b49d;
    color: #3b1d14;
    font-family: Tahoma, sans-serif;
    direction: rtl;
">

    <table
        role="presentation"
        width="100%"
        cellspacing="0"
        cellpadding="0"
        border="0"
        style="border-collapse: collapse;"
    >
        <tr>
            <td align="center">

                <table
                    role="presentation"
                    width="100%"
                    cellspacing="0"
                    cellpadding="0"
                    border="0"
                    style="
                        max-width: 480px;
                        border: 2px solid #3b1d14;
                        background-color: #d3b49d;
                        border-collapse: collapse;
                    "
                >
                    <!-- Logo -->
                    <tr>
                        <td align="center" style="padding: 35px 20px 20px;">
                            <h1 style="
                                margin: 0;
                                font-size: 40px;
                                font-weight: 900;
                                color: #3b1d14;
                                font-family: Tahoma, sans-serif;
                            ">
                                یاد
                            </h1>
                        </td>
                    </tr>

                    <!-- Content -->
                    <tr>
                        <td align="center" style="
                            padding: 10px 25px 40px;
                            text-align: center;
                            color: #3b1d14;
                        ">

                            <p style="
                                margin: 0 0 12px;
                                font-size: 24px;
                                font-weight: bold;
                            ">
                                درود!
                            </p>

                            <p style="
                                margin: 0 0 20px;
                                font-size: 15px;
                                font-weight: bold;
                                line-height: 1.8;
                            ">
                                مرسی که یاد رو انتخاب کردی xD
                            </p>

                            <p style="
                                margin: 0 0 5px;
                                font-size: 15px;
                                font-weight: bold;
                            ">
                                کد ورودت:
                            </p>

                            <p dir="ltr" style="
                                margin: 0;
                                font-size: 32px;
                                font-weight: 900;
                                letter-spacing: 5px;
                                color: #a32a22;
                            ">
                                {{ code }}
                            </p>

                        </td>
                    </tr>
                </table>

            </td>
        </tr>
    </table>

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
