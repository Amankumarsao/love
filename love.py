<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>For My Love 💕</title>
    <style>
        body { background: #FFF5F7; font-family: 'Quicksand', sans-serif; overflow-x: hidden; text-align: center; }
        .balloon { position: absolute; bottom: -100px; animation: floatUp linear infinite; }
        @keyframes floatUp { 0% { transform: translateY(0); opacity: 0; } 50% { opacity: 1; } 100% { transform: translateY(-110vh); opacity: 0; } }
        .main { max-width: 500px; margin: 50px auto; padding: 20px; background: white; border-radius: 20px; box-shadow: 0 10px 25px rgba(0,0,0,0.1); }
        .heart { font-size: 20px; position: absolute; animation: fall linear infinite; }
        @keyframes fall { to { transform: translateY(100vh); } }
        button { background: #FF6B8A; color: white; border: none; padding: 15px 30px; border-radius: 50px; cursor: pointer; font-size: 16px; margin-top: 20px; }
    </style>
</head>
<body>

<div id="balloons"></div>
<div class="main">
    <h1>For My Love 💕</h1>
    <p>I am so sorry we fought. You mean the world to me.</p>
    
    <div id="photo-section">
        <input type="file" id="fileInput" accept="image/*" style="display:none">
        <div onclick="document.getElementById('fileInput').click()" style="cursor:pointer; border: 2px dashed #FFB3C6; padding: 20px;">
            📸 Tap here to upload our photo!
            <img id="uploadedImg" style="max-width:100%; display:none; margin-top:10px;">
        </div>
    </div>

    <div id="joke-box" style="margin-top:20px; padding: 20px; background: #fce4ec; border-radius: 15px;">
        <p id="jokeText">Click the button for a smile! ✨</p>
    </div>
    
    <button onclick="nextJoke()">Show me another joke!</button>
</div>

<script>
    const jokes = [
        "Why did I give you a map? Because I keep getting lost in your eyes.",
        "Are you a magician? Because whenever I look at you, everyone else disappears.",
        "I'm not a photographer, but I can definitely picture us together forever.",
        "Do you have a name, or can I call you mine?"
    ];
    
    function nextJoke() {
        document.getElementById('jokeText').innerText = jokes[Math.floor(Math.random() * jokes.length)];
    }

    // Photo preview
    document.getElementById('fileInput').addEventListener('change', function(e) {
        const reader = new FileReader();
        reader.onload = function(event) {
            const img = document.getElementById('uploadedImg');
            img.src = event.target.result;
            img.style.display = 'block';
        }
        reader.readAsDataURL(e.target.files[0]);
    });

    // Create balloons
    for(let i=0; i<5; i++) {
        let b = document.createElement('div');
        b.className = 'balloon';
        b.style.left = Math.random() * 90 + 'vw';
        b.style.animationDuration = (5 + Math.random() * 5) + 's';
        b.innerHTML = '🎈';
        document.getElementById('balloons').appendChild(b);
    }
</script>
</body>
</html>
