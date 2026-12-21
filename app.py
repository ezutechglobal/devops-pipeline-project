from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>Trinitech DevOps CI/CD Pipeline</h1>

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Ezutech Residential Care | Group Home</title>

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: Arial, sans-serif;
        }

        body {
            background: #f8fafc;
            color: #333;
            line-height: 1.6;
        }

        header {
            background: #164e63;
            color: white;
            padding: 20px 8%;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
        }

        header h1 {
            font-size: 24px;
        }

        nav a {
            color: white;
            text-decoration: none;
            margin-left: 20px;
            font-weight: bold;
        }

        nav a:hover {
            color: #facc15;
        }

        .hero {
            background: linear-gradient(
                rgba(15, 55, 70, 0.75),
                rgba(15, 55, 70, 0.75)
            ), url('https://images.unsplash.com/photo-1576091160399-112ba8d25d1d')
            center/cover;
            min-height: 450px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            text-align: center;
            color: white;
            padding: 40px 20px;
        }

        .hero h2 {
            font-size: 42px;
            margin-bottom: 15px;
        }

        .hero p {
            font-size: 19px;
            max-width: 650px;
            margin-bottom: 25px;
        }

        .btn {
            background: #eab308;
            color: #222;
            padding: 13px 25px;
            text-decoration: none;
            border-radius: 5px;
            font-weight: bold;
        }

        section {
            padding: 60px 8%;
            text-align: center;
        }

        section h2 {
            color: #164e63;
            margin-bottom: 20px;
            font-size: 30px;
        }

        .about p {
            max-width: 800px;
            margin: auto;
        }

        .services {
            background: #eaf3f6;
        }

        .service-container {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 25px;
            margin-top: 30px;
        }

        .service-card {
            background: white;
            padding: 30px;
            width: 250px;
            border-radius: 10px;
            box-shadow: 0 3px 12px rgba(0,0,0,0.08);
        }

        .service-card h3 {
            color: #164e63;
            margin-bottom: 12px;
        }

        .why-us {
            background: white;
        }

        .contact {
            background: #eaf3f6;
        }

        form {
            max-width: 550px;
            margin: 25px auto;
            display: flex;
            flex-direction: column;
            gap: 15px;
        }

        input, textarea {
            padding: 14px;
            border: 1px solid #ccc;
            border-radius: 5px;
            font-size: 16px;
        }

        button {
            background: #164e63;
            color: white;
            border: none;
            padding: 15px;
            border-radius: 5px;
            font-size: 16px;
            cursor: pointer;
        }

        footer {
            background: #164e63;
            color: white;
            text-align: center;
            padding: 25px;
        }

        @media (max-width: 650px) {
            header {
                flex-direction: column;
                gap: 15px;
            }

            nav a {
                margin: 5px;
                display: inline-block;
            }

            .hero h2 {
                font-size: 30px;
            }
        }
    </style>
</head>

<body>

<header>
    <h1>Ezutech Residential Care</h1>

    <nav>
        <a href="#home">Home</a>
        <a href="#about">About</a>
        <a href="#services">Services</a>
        <a href="#contact">Contact</a>
    </nav>
</header>

<section class="hero" id="home">
    <h2>A Place to Call Home</h2>

    <p>
        Providing compassionate residential care,
        dignity, comfort, and support in a welcoming
        home environment.
    </p>

    <a href="#contact" class="btn">Contact Us Today</a>
</section>

<section class="about" id="about">
    <h2>About Our Group Home</h2>

    <p>
        At Ezutech Residential Care, we believe everyone
        deserves a safe, comfortable, and supportive place
        to call home. Our mission is to provide personalized
        care while promoting independence, dignity,
        respect, and quality of life.
    </p>
</section>

<section class="services" id="services">
    <h2>Our Services</h2>

    <div class="service-container">

        <div class="service-card">
            <h3>Personal Care</h3>
            <p>
                Assistance with daily living activities
                and personal needs.
            </p>
        </div>

        <div class="service-card">
            <h3>24/7 Support</h3>
            <p>
                Support and supervision based on
                residents' individual care plans.
            </p>
        </div>

        <div class="service-card">
            <h3>Medication Support</h3>
            <p>
                Medication assistance and oversight
                consistent with applicable regulations.
            </p>
        </div>

        <div class="service-card">
            <h3>Daily Activities</h3>
            <p>
                Encouraging social interaction,
                recreational activities, and independence.
            </p>
        </div>

    </div>
</section>

<section class="why-us">
    <h2>Why Choose Us?</h2>

    <p>
        ✔ Compassionate and respectful care
        <br><br>
        ✔ Safe and welcoming environment
        <br><br>
        ✔ Individualized support
        <br><br>
        ✔ Focus on independence and dignity
        <br><br>
        ✔ Family communication and involvement
    </p>
</section>

<section class="contact" id="contact">
    <h2>Contact Us</h2>

    <p>
        We would love to hear from you.
        Contact us to learn more about our residential care services.
    </p>

    <form action="#" method="POST">
        <input type="text" name="name"
            placeholder="Your Name" required>

        <input type="email" name="email"
            placeholder="Your Email" required>

        <input type="tel" name="phone"
            placeholder="Your Phone Number">

        <textarea name="message" rows="5"
            placeholder="How can we help you?"></textarea>

        <button type="submit">Send Message</button>
    </form>
</section>

<footer>
    <p>&copy; 2026 Ezutech Residential Care.
       All Rights Reserved.</p>
    <p>Maryland, USA</p>
</footer>

</body>
</html>

    <p>Application Status: Running</p>
    <p>Version: 1.3</p>
    """


@app.route("/health")
def health():
    return jsonify(
        application="trinitech-devops-app",
        status="healthy",
        version="1.3"
    ), 200


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=8080
    )
