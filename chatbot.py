<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Karpagam Website</title>
    <style>
        /* Reset */
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: Arial, sans-serif;
        }

        /* Header */
        header {
            background-color: #004080;
            color: white;
            padding: 20px;
            text-align: center;
        }

        /* Navigation */
        nav {
            background-color: #0066cc;
            padding: 10px;
            text-align: center;
        }

        nav a {
            color: white;
            text-decoration: none;
            margin: 15px;
            font-weight: bold;
        }

        nav a:hover {
            color: yellow;
        }

        /* Banner */
        .banner {
            background-image: url('https://via.placeholder.com/1200x400');
            height: 400px;
            background-size: cover;
            background-position: center;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-size: 40px;
            font-weight: bold;
        }

        /* Content */
        .container {
            padding: 40px;
            text-align: center;
        }

        .container h2 {
            color: #004080;
            margin-bottom: 20px;
        }

        .container p {
            font-size: 18px;
            line-height: 1.6;
        }

        /* Footer */
        footer {
            background-color: #004080;
            color: white;
            text-align: center;
            padding: 15px;
            margin-top: 20px;
        }

    </style>
</head>
<body>

<header>
    <h1>Karpagam Website</h1>
    <p>Welcome to Karpagam Institution</p>
</header>

<nav>
    <a href="#">Home</a>
    <a href="#">About</a>
    <a href="#">Courses</a>
    <a href="#">Admissions</a>
    <a href="#">Contact</a>
</nav>

<div class="banner">
    Karpagam College
</div>

<div class="container">
    <h2>About Karpagam</h2>
    <p>
        Karpagam is one of the leading educational institutions providing quality education
        in engineering, arts, science, and technology. Our mission is to develop skilled
        professionals and leaders for the future.
    </p>
</div>

<footer>
    <p>© 2026 Karpagam Institution | All Rights Reserved</p>
</footer>

</body>
</html>