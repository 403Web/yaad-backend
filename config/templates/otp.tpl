{% extends 'mail_templated/base.tpl' %}

{% block html %}
<!DOCTYPE html>
<html lang="fa">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>یاد | کد تایید</title>
    <!-- links -->
        <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/js/bootstrap.bundle.min.js"
        integrity="sha384-FKyoEForCGlyvwx9Hj09JcYn3nv7wiPVlz7YYwJrWVcXK/BmnVDxM+D2scQbITxI"
        crossorigin="anonymous"></script>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/css/bootstrap.rtl.min.css" integrity="sha384-fFMX5LqaHoT6olm8r/JTe3Dg4+vFEFXrVlhIo8IGs96iA+JhgKLLYwY4y2fHeyMY" crossorigin="anonymous">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.13.1/font/bootstrap-icons.min.css">
</head>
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
        --d: 1
    }


    body{
        height: 100vh;
        
        background: var(--bg);
        color: var(--ink);
        font-family: 'unixel', Tahoma, sans-serif;
    }

    *{
        margin: 0;
        padding: 0;
    }

    .back-icon{
        left: 95%;
    }

    .signin-box{
        width: 30%;
    }

    @media (max-width: 991.98px) { 
        .signin-box{
            width: 50%;
        }
        @media (max-width: 575.98px) { 
            .signin-box{
                width: 80%;
            }
        }
    }

    .border-box{
        border:2px solid #3b1d14 ;
        padding: 30px;
    }

    .code{
        letter-spacing: 4px;
    }
</style>
<body class="d-flex justify-content-center align-items-center" dir="rtl">
    <section class="d-flex signin-box">
        <div class="container shadow-sm w-100 border-box">
            <div class="position-relative my-4">
                <div class="logo d-flex justify-content-center p-0">
                    <h1 class="fs-1 fw-bolder">یاد</h1>
                </div>
            </div>
            <div class="d-flex flex-column align-items-center">
                <span class="fs-4 fw-bold mb-2">درود!</span>
                <p class="fw-bold">مرسی که یاد رو انتخاب کردی xD</p>
                <p class="fw-bold">کد ورودت:</p>
                <span class="code fw-bolder fs-2">{{ code }}</span>
            </div>
        </div>
    </section>
</body>
</html>
{% endblock %}

{% block text %}
درود!
مرسی که یاد رو انتخاب کردی xD
کد ورودت:
{{ code }}
{% endblock %}
