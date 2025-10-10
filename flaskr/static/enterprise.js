// Get references to elements

const postsBtn = document.getElementById('postsBtn');
const newPostMenu = document.getElementById('newPostMenu');

// ====================== SKILLS ======================
const skillsSearch = document.getElementById('skillsSearch');
const skillsMenu = document.getElementById('skillsMenu');
const skillsInput = document.getElementById('skills');
const selectedSkillsDisplay = document.getElementById('selectedSkillsDisplay');
const addSkillContainer = document.getElementById('addSkillContainer');
const addSkillInput = document.getElementById('addSkillInput');
let selectedSkills = [];

// ====================== CONTRACT TYPES ======================
const contractSearch = document.getElementById('contractSearch');
const contractMenu = document.getElementById('contractMenu');
const contractInput = document.getElementById('contractType');
const selectedContractsDisplay = document.getElementById('selectedContractsDisplay');
const addContractContainer = document.getElementById('addContractContainer');
const addContractInput = document.getElementById('addContractInput');
let selectedContracts = [];

// Toggle visibility of the new post form
postsBtn.addEventListener('click', () => {
    newPostMenu.classList.toggle('menu-visible');
});
newPostMenu.classList.add("menu-visible");

// ====================== SKILLS ======================

// Show dropdown when search input is focused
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

// Function to update the selected skills display
function updateSelectedSkillsDisplay() {
    selectedSkillsDisplay.innerHTML = '';
    selectedSkills.forEach(skill => {
        const span = document.createElement('span');
        span.textContent = skill;
        span.className = 'selected-skill-item';
        span.style.cursor = 'pointer';
        span.style.marginRight = '8px';
        span.style.background = '#d0e3ff';
        span.style.padding = '2px 6px';
        span.style.borderRadius = '4px';
        span.addEventListener('click', () => {
            // Remove from selectedSkills
            selectedSkills = selectedSkills.filter(s => s !== skill);
            // Update hidden input
            skillsInput.value = selectedSkills.join(', ');
            // Show the skill back in dropdown
            skillsMenu.querySelectorAll('.dropdown-item').forEach(item => {
                if (item.getAttribute('data-value') === skill) {
                    item.style.display = 'block';
                    item.classList.remove('selected');
                }
            });
            updateSelectedSkillsDisplay();
        });
        selectedSkillsDisplay.appendChild(span);
    });
    skillsInput.value = selectedSkills.join(', ');
    let test = document.getElementById("skill")
    test.value = skillsInput.value
}

// Handle skill selection from dropdown
skillsMenu.querySelectorAll('.dropdown-item').forEach(item => {
    item.addEventListener('click', () => {
        const skill = item.getAttribute('data-value');
        if (skill === 'Other') {
            skillsMenu.classList.remove('show');
            addSkillContainer.classList.add('show');
        } else {
            if (!selectedSkills.includes(skill)) {
                selectedSkills.push(skill);
                item.style.display = 'none'; // hide selected skill
            }
            updateSelectedSkillsDisplay();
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
    skillsMenu.classList.add('show');
});

// Add custom skill
addSkillInput.addEventListener('keypress', (event) => {
    if (event.key === 'Enter') {
        event.preventDefault();
        const newSkill = addSkillInput.value.trim();
        if (newSkill && !selectedSkills.includes(newSkill) && newSkill.length <= 50) {
            selectedSkills.push(newSkill);

            const newItem = document.createElement('div');
            newItem.className = 'dropdown-item';
            newItem.setAttribute('data-value', newSkill);
            newItem.textContent = newSkill;
            newItem.style.display = 'none'; // hide because already selected
            skillsMenu.insertBefore(newItem, skillsMenu.querySelector('[data-value="Other"]'));

            newItem.addEventListener('click', () => {
                if (!selectedSkills.includes(newSkill)) {
                    selectedSkills.push(newSkill);
                    newItem.style.display = 'none';
                    updateSelectedSkillsDisplay();
                }
            });

            addSkillInput.value = '';
            addSkillContainer.classList.remove('show');
            updateSelectedSkillsDisplay();
        } else {
            alert('Invalid skill or already selected.');
        }
    }
});

// ====================== CONTRACT TYPES (exact same system) ======================

// Show dropdown when search input is focused
contractSearch.addEventListener('focus', () => {
    contractMenu.classList.add('show');
});

// Close dropdown when clicking outside
document.addEventListener('click', (event) => {
    if (!contractSearch.contains(event.target) && !contractMenu.contains(event.target) && !addContractContainer.contains(event.target)) {
        contractMenu.classList.remove('show');
        addContractContainer.classList.remove('show');
    }
});

// Function to update the selected contracts display
function updateSelectedContractsDisplay() {
    selectedContractsDisplay.innerHTML = '';
    selectedContracts.forEach(contract => {
        const span = document.createElement('span');
        span.textContent = contract;
        span.className = 'selected-contract-item';
        span.style.cursor = 'pointer';
        span.style.marginRight = '8px';
        span.style.background = '#d0e3ff';
        span.style.padding = '2px 6px';
        span.style.borderRadius = '4px';
        span.addEventListener('click', () => {
            // Remove from selectedContracts
            selectedContracts = selectedContracts.filter(c => c !== contract);
            // Update hidden input
            contractInput.value = selectedContracts.join(', ');
            // Show the contract back in dropdown
            contractMenu.querySelectorAll('.dropdown-item').forEach(item => {
                if (item.getAttribute('data-value') === contract) {
                    item.style.display = 'block';
                    item.classList.remove('selected');
                }
            });
            updateSelectedContractsDisplay();
        });
        selectedContractsDisplay.appendChild(span);
    });
    contractInput.value = selectedContracts.join(', ');
    let test = document.getElementById("contract_selected")
    test.value = contractInput.value
}

// Handle contract selection from dropdown
contractMenu.querySelectorAll('.dropdown-item').forEach(item => {
    item.addEventListener('click', () => {
        const contract = item.getAttribute('data-value');
        if (contract === 'Other') {
            contractMenu.classList.remove('show');
            addContractContainer.classList.add('show');
        } else {
            if (!selectedContracts.includes(contract)) {
                selectedContracts.push(contract);
                item.style.display = 'none'; // hide selected contract
            }
            updateSelectedContractsDisplay();
        }
    });
});

// Filter contracts based on search input
contractSearch.addEventListener('input', () => {
    const searchText = contractSearch.value.toLowerCase();
    contractMenu.querySelectorAll('.dropdown-item').forEach(item => {
        const contract = item.getAttribute('data-value').toLowerCase();
        if (contract.includes(searchText) || contract === 'other') {
            item.style.display = 'block';
        } else {
            item.style.display = 'none';
        }
    });
    contractMenu.classList.add('show');
});

// Add custom contract
addContractInput.addEventListener('keypress', (event) => {
    if (event.key === 'Enter') {
        event.preventDefault();
        const newContract = addContractInput.value.trim();
        if (newContract && !selectedContracts.includes(newContract) && newContract.length <= 50) {
            selectedContracts.push(newContract);

            const newItem = document.createElement('div');
            newItem.className = 'dropdown-item';
            newItem.setAttribute('data-value', newContract);
            newItem.textContent = newContract;
            newItem.style.display = 'none'; // hide because already selected
            contractMenu.insertBefore(newItem, contractMenu.querySelector('[data-value="Other"]'));

            newItem.addEventListener('click', () => {
                if (!selectedContracts.includes(newContract)) {
                    selectedContracts.push(newContract);
                    newItem.style.display = 'none';
                    updateSelectedContractsDisplay();
                }
            });

            addContractInput.value = '';
            addContractContainer.classList.remove('show');
            updateSelectedContractsDisplay();
        } else {
            alert('Invalid contract or already selected.');
        }
    }
});

// ====================== VALIDATION ======================
document.getElementById('newPostForm').addEventListener('submit', (event) => {
    if (selectedSkills.length === 0) {
        event.preventDefault();
        alert('Please select at least one skill.');
    } else if (skillsInput.value.length > 200) {
        event.preventDefault();
        alert('Selected skills exceed 200 characters.');
    }

    if (selectedContracts.length === 0) {
        event.preventDefault();
        alert('Please select at least one contract type.');
    }
});

const salaryInputs = [document.getElementById('minSalary'), document.getElementById('maxSalary')];

salaryInputs.forEach(input => {
    // Créer le div d'erreur sous le champ si pas déjà présent
    let errorDiv = document.createElement('div');
    errorDiv.classList.add('salary-error');
    errorDiv.style.color = 'red';
    errorDiv.style.marginTop = '3px';
    input.parentNode.appendChild(errorDiv);

    input.addEventListener('input', () => {
        if (/[^0-9]/.test(input.value)) {
            errorDiv.textContent = "Veuillez entrer un chiffre";
            // Supprimer les caractères non numériques
            input.value = input.value.replace(/[^0-9]/g, '');
        } else {
            errorDiv.textContent = "";
        }
    });
});