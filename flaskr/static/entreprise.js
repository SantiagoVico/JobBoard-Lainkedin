// Get references to elements
const postsBtn = document.getElementById('postsBtn');
const newPostMenu = document.getElementById('newPostMenu');
const skillsSearch = document.getElementById('skillsSearch');
const skillsMenu = document.getElementById('skillsMenu');
const skillsInput = document.getElementById('skills');
const selectedSkillsDisplay = document.getElementById('selectedSkillsDisplay');
const addSkillContainer = document.getElementById('addSkillContainer');
const addSkillInput = document.getElementById('addSkillInput');
let selectedSkills = [];

// Toggle visibility of the new post form
postsBtn.addEventListener('click', () => {
    newPostMenu.classList.toggle('menu-visible');
});
newPostMenu.classList.add("menu-visible");

// Show dropdown when search input is focused or clicked
skillsSearch.addEventListener('focus', () => {
    skillsMenu.classList.add('show');
});

// Close dropdown when clicking outside
document.addEventListener('click', (event) => {
    if (!skillsSearch.contains(event.target) && !skillsMenu.contains(event.target) && !addSkillContainer.contains(event.target)) {
        skillsMenu.classList.remove('show');
        addSkillContainer.classList.remove('show');
    }
});

// Handle skill selection
skillsMenu.querySelectorAll('.dropdown-item').forEach(item => {
    item.addEventListener('click', () => {
        const skill = item.getAttribute('data-value');
        if (skill === 'Other') {
            skillsMenu.classList.remove('show'); // Close dropdown
            addSkillContainer.classList.add('show');
        } else {
            if (selectedSkills.includes(skill)) {
                selectedSkills = selectedSkills.filter(s => s !== skill);
                item.classList.remove('selected');
            } else {
                selectedSkills.push(skill);
                item.classList.add('selected');
            }
            // Update hidden input and display
            skillsInput.value = selectedSkills.join(', ');
            selectedSkillsDisplay.textContent = selectedSkills.length > 0 ? `Selected: ${selectedSkills.join(', ')}` : '';
        }
    });
});

// Filter skills based on search input
skillsSearch.addEventListener('input', () => {
    const searchText = skillsSearch.value.toLowerCase();
    skillsMenu.querySelectorAll('.dropdown-item').forEach(item => {
        const skill = item.getAttribute('data-value').toLowerCase();
        if (skill.includes(searchText) || skill === 'other') {
            item.style.display = 'block';
        } else {
            item.style.display = 'none';
        }
    });
    skillsMenu.classList.add('show'); // Keep dropdown open while typing
});

// Add custom skill when pressing Enter
addSkillInput.addEventListener('keypress', (event) => {
    if (event.key === 'Enter') {
        event.preventDefault(); // Prevent form submission
        const newSkill = addSkillInput.value.trim();
        if (newSkill && !selectedSkills.includes(newSkill) && newSkill.length <= 50) {
            // Add to selected skills
            selectedSkills.push(newSkill);
            // Add to dropdown menu
            const newItem = document.createElement('div');
            newItem.className = 'dropdown-item selected';
            newItem.setAttribute('data-value', newSkill);
            newItem.textContent = newSkill;
            newItem.addEventListener('click', () => {
                const skill = newItem.getAttribute('data-value');
                if (selectedSkills.includes(skill)) {
                    selectedSkills = selectedSkills.filter(s => s !== skill);
                    newItem.classList.remove('selected');
                } else {
                    selectedSkills.push(skill);
                    newItem.classList.add('selected');
                }
                skillsInput.value = selectedSkills.join(', ');
                selectedSkillsDisplay.textContent = selectedSkills.length > 0 ? `Selected: ${selectedSkills.join(', ')}` : '';
            });
            skillsMenu.insertBefore(newItem, skillsMenu.querySelector('[data-value="Other"]'));
            // Update hidden input and display
            skillsInput.value = selectedSkills.join(', ');
            selectedSkillsDisplay.textContent = `Selected: ${selectedSkills.join(', ')}`;
            // Clear input and hide container
            addSkillInput.value = '';
            addSkillContainer.classList.remove('show');
        } else if (!newSkill) {
            alert('Please enter a skill.');
        } else if (selectedSkills.includes(newSkill)) {
            alert('This skill is already selected.');
        } else {
            alert('Skill name must be 50 characters or less.');
        }
    }
});

// Validate skills on form submission
document.getElementById('newPostForm').addEventListener('submit', (event) => {
    if (selectedSkills.length === 0) {
        event.preventDefault();
        alert('Please select at least one skill.');
    } else if (skillsInput.value.length > 200) {
        event.preventDefault();
        alert('Selected skills exceed 200 characters.');
    }
});