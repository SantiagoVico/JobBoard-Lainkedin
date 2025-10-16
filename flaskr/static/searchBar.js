let lastScrollTop = window.pageYOffset || document.documentElement.scrollTop;
let b_Should_Hide = false;
const searchBar = document.querySelector('.search-bar');

searchBar.style.top = '2.5vh';

const input = document.getElementById('searchbar');
const button = document.querySelector('.invisible');

input.addEventListener('keypress', function(event) {
    if (event.key === 'Enter') {
        event.preventDefault();
        button.click();
    }
});