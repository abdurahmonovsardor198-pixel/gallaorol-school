from flask import Flask, render_template_string, jsonify

app = Flask(__name__)

teachers = [
    {
        "name": "Xojiboyeva Ma’mura",
        "subject": "Ingliz tili",
        "result": "90 ball",
        "level": "Oliy toifa",
        "image": "https://i.postimg.cc/X7wjkS2b/IMG-2823.jpg"
    },
    {
        "name": "Mamatov Zokir Asadullayevich",
        "subject": "Matematika",
        "result": "84 ball",
        "level": "Navbatdan tashqari oliy toifa",
        "image": "https://i.postimg.cc/zvn2LjqJ/IMG-2832.jpg"
    },
    {
        "name": "Mamadaliyev Inoyatulla Orifjon o'g'li",
        "subject": "Kimyo",
        "result": "84 ball",
        "level": "Navbatdan tashqari oliy toifa",
        "image": "https://i.postimg.cc/gkxnPTcC/IMG-2833.jpg"
    }
]

html = """
<!DOCTYPE html>
<html lang="uz">
<head>
<meta charset="UTF-8">
<title>G‘allaorol IM</title>

<link rel="stylesheet"
href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css">

<style>
body{margin:0;font-family:Arial;background:#000;color:white}
.page{display:none;min-height:100vh}
.page.active{display:block}

/* HERO */
.hero{
height:100vh;
background:url('https://i.postimg.cc/L559Vn0s/IMG-2821.jpg') center/cover no-repeat;
display:flex;
flex-direction:column;
justify-content:center;
align-items:flex-start;
padding-left:8%;
}

.hero h1{font-size:48px}
.hero h2{font-size:26px;margin:15px 0 25px}

button{
padding:14px 30px;
border:none;
border-radius:30px;
background:#003366;
color:white;
cursor:pointer;
margin:5px;
}

.hero-socials{
position:absolute;
bottom:25px;
right:35px;
}

.hero-socials a{
color:white;
font-size:28px;
margin-left:15px;
}

/* TEACHERS */
.teachers{
padding:60px 20px;
background:url('https://i.postimg.cc/g2p478mK/IMG-2830.jpg') center/cover no-repeat;
}

.teacher-box{
background:rgba(0,0,0,0.5);
border-radius:20px;
overflow:hidden;
margin:15px auto;
width:300px;
}

.teacher-box img{
width:100%;
height:250px;
object-fit:cover;
}

.teacher-info{padding:15px}

.back{
margin-top:20px;
}
</style>
</head>
<body>

<!-- HOME -->
<section id="home" class="page active">
<div class="hero">
<h1>Xush kelibsiz</h1>
<h2>G‘allaorol tumani<br>Ixtisoslashtirilgan maktabi</h2>

<button onclick="openPage('teachers')">Ustozlar</button>

<div class="hero-socials">
<a href="#"><i class="fab fa-telegram"></i></a>
<a href="#"><i class="fab fa-instagram"></i></a>
<a href="#"><i class="fab fa-facebook"></i></a>
</div>
</div>
</section>

<!-- TEACHERS -->
<section id="teachers" class="page">
<div class="teachers">
<h2>Ustozlar</h2>
<div id="teachersContainer"></div>
<button class="back" onclick="openPage('home')">⬅ Orqaga</button>
</div>
</section>

<script>
function openPage(id){
document.querySelectorAll('.page').forEach(p=>p.classList.remove('active'));
document.getElementById(id).classList.add('active');

if(id==='teachers'){loadTeachers()}
}

function loadTeachers(){
fetch('/teachers')
.then(res=>res.json())
.then(data=>{
const container=document.getElementById('teachersContainer');
container.innerHTML='';

data.forEach(t=>{
container.innerHTML += `
<div class="teacher-box">
<img src="${t.image}">
<div class="teacher-info">
<h3>${t.name}</h3>
<p><b>Fan:</b> ${t.subject}</p>
<p><b>Natija:</b> ${t.result}</p>
<p><b>Toifa:</b> ${t.level}</p>
</div>
</div>
`;
});
});
}
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html)

@app.route("/teachers")
def get_teachers():
    return jsonify(teachers)

if name == "__main__":
    app.run(debug=True)