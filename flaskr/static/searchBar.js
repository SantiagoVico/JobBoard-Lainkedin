let lastScrollTop = window.pageYOffset || document.documentElement.scrollTop;
let b_Should_Hide = false;
const searchBar = document.querySelector('.search-bar');

searchBar.style.top = '2.5vh';


searchBar.addEventListener('keypress', function (e) {
    if (e.key === 'Enter') {
        // Use searchBar.value to get the value of the input field
        // Place your search logic here
        console.log('Search for:', searchBar.value);

        // Clear the input field and remove focus
        searchBar.value = "";
        searchBar.blur();
    }
});