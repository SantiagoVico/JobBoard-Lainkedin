let lastScrollTop = window.pageYOffset || document.documentElement.scrollTop;
let b_Should_Hide = false;
const searchBar = document.querySelector('.search-bar');

searchBar.style.top = '5vh';

window.addEventListener(
    'scroll',
    function handleScroll() {
        const scrollTopPosition =
            window.pageYOffset || document.documentElement.scrollTop;

        if (scrollTopPosition > lastScrollTop)
            b_Should_Hide = true;
        else if (scrollTopPosition < lastScrollTop)
            b_Should_Hide = false;
        lastScrollTop =
            scrollTopPosition <= 0 ? 0 : scrollTopPosition;
        searchBar.style.top = b_Should_Hide ? '-6vh' : '5vh';
    },
    false,
);
searchBar.addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
        // Use searchBar.value to get the value of the input field
        // Place your search logic here
        console.log('Search for:', searchBar.value);

        // Clear the input field and remove focus
        searchBar.value = "";
        searchBar.blur();
    }
});