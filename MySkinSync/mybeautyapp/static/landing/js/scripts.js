window.onscroll = function () {scrollFunction();};

function scrollFunction() {
if (document.body.scrollTop > 20 || document.documentElement.scrollTop > 20) {

document.getElementById("navbar").style.background = "#501e27";
} else {

document.getElementById("navbar").style.background = "none";
}
}

// --- Dynamic Navbar & Auth Logic ---
document.addEventListener('DOMContentLoaded', function() {
    updateNavbar();
});

function updateNavbar() {
    const user = JSON.parse(localStorage.getItem('currentUser'));
    const navbarNav = document.querySelector('.navbar-nav');
    
    if (user) {
        // Logged In Design
        let menuItems = `
            <li class="nav-item"><a style="color: black;" class="nav-link" href="index.html">Home</a></li>&nbsp;&nbsp;
            <li class="nav-item"><a style="color: black;" class="nav-link" href="about.html">About Us</a></li>&nbsp;&nbsp;
            <li class="nav-item"><a style="color: black;" class="nav-link" href="skin-profile.html">Skin Profile</a></li>&nbsp;&nbsp;
            <li class="nav-item"><a style="color: black;" class="nav-link" href="#" onclick="logout()">Logout (${user.name})</a></li>
        `;
        
        // Admin specific extra
        if (user.role === 'admin') {
             menuItems += `&nbsp;&nbsp;<li class="nav-item"><a style="color: black; font-weight:bold;" class="nav-link" href="#">Admin Panel</a></li>`;
        }
        
        navbarNav.innerHTML = menuItems;
    } else {
        // Guest Design (Default)
        // No changes needed if HTMl is already set for guests, but we can enforce it here if we want strictly JS control.
        // For now, we leave the HTML as default and only override if logged in, OR we can override always to be safe.
        // Let's override always to ensure consistency.
        navbarNav.innerHTML = `
            <li class="nav-item"><a style="color: black;" class="nav-link" href="index.html">Home</a></li>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
            <li class="nav-item"><a style="color: black;" class="nav-link" href="about.html">About Us</a></li>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
            <li class="nav-item"><a style="color: black;" class="nav-link" href="login.html">Login</a></li>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
           <li class="nav-item"><a style="color: black;" class="nav-link" href="contact.html">Contact</a></li>
        `;
    }
}

function logout() {
    localStorage.removeItem('currentUser');
    window.location.href = 'index.html';
}