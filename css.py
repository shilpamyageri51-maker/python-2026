<!DOCTYPE html>
<html>
<head>
    <title>Food Palace</title>

    <style>
        /* 1. Element Selector */
        body {
            font-family: Arial;
            margin: 0;
            background-color: #f4f4f4;
        }

        /* 2. ID Selector */
        #main-header {
            background-color: darkred;
            color: white;
            text-align: center;
            padding: 20px;
        }

        /* 3. Class Selector */
        .menu-item {
            background-color: white;
            margin: 15px;
            padding: 15px;
            border-radius: 10px;
            box-shadow: 0 0 8px gray;
        }

        /* 4. Group Selector */
        h2, h3 {
            color: darkred;
        }

        /* 5. Descendant Selector */
        .menu-item p {
            font-size: 14px;
        }

        /* 6. Child Selector */
        nav > a {
            color: white;
            text-decoration: none;
            margin: 10px;
            font-weight: bold;
        }

        /* 7. Attribute Selector */
        input[type="text"] {
            padding: 8px;
            width: 200px;
            margin: 5px 0;
        }

        /* 8. Pseudo-class Selector */
        nav > a:hover {
            color: yellow;
        }

        button:hover {
            background-color: black;
        }

        nav {
            background-color: #333;
            padding: 10px;
            text-align: center;
        }

        button {
            background-color: darkred;
            color: white;
            border: none;
            padding: 8px 15px;
            border-radius: 5px;
            cursor: pointer;
        }

        footer {
            background-color: darkred;
            color: white;
            text-align: center;
            padding: 10px;
        }
    </style>
</head>

<body>

<header id="main-header">
    <h1>Food Palace Restaurant</h1>
    <p>Best Food in Town</p>
</header>

<nav>
    <a href="#">Home</a>
    <a href="#">Menu</a>
    <a href="#">Contact</a>
</nav>

<section>
    <h2>Our Menu</h2>

    <div class="menu-item">
        <h3>Paneer Tikka</h3>
        <p>Spicy grilled paneer with mint chutney.</p>
        <p><strong>Price: ₹220</strong></p>
        <button>Order Now</button>
    </div>

    <div class="menu-item">
        <h3>Veg Pizza</h3>
        <p>Cheesy pizza with fresh vegetables.</p>
        <p><strong>Price: ₹299</strong></p>
        <button>Order Now</button>
    </div>
</section>

<section>
    <h2>Book a Table</h2>
    <form>
        <input type="text" placeholder="Enter Your Name"><br>
        <input type="text" placeholder="Phone Number"><br>
        <button type="submit">Book Now</button>
    </form>
</section>

<footer>
    <p>© 2026 Food Palace | All Rights Reserved</p>
</footer>

</body>
</html>