document.addEventListener('DOMContentLoaded', () => {
    loadContacts();

    document.getElementById('contactForm').addEventListener('submit', async (e) => {
        e.preventDefault();
        const contactId = document.getElementById('contactId').value;
        const contactData = {
            first_name: document.getElementById('firstName').value,
            last_name: document.getElementById('lastName').value,
            email: document.getElementById('email').value,
            phone: document.getElementById('phone').value
        };

        const method = contactId ? 'PUT' : 'POST';
        const url = contactId ? `/api/contacts/${contactId}` : '/api/contacts';

        try {
            const response = await fetch(url, {
                method: method,
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(contactData)
            });

            const result = await response.json();
            if (response.ok) {
                showToast(result.message, 'success');
                closeModal();
                loadContacts();
            } else {
                showToast(result.error, 'error');
            }
        } catch (error) {
            showToast('Something went wrong', 'error');
        }
    });
});

async function loadContacts() {
    const response = await fetch('/api/contacts');
    const contacts = await response.json();
    const container = document.getElementById('contactsList');
    
    if (contacts.length === 0) {
        container.innerHTML = `<div style="grid-column: 1/-1; text-align: center; padding: 3rem; color: var(--text-muted);">No contacts found. Add your first one!</div>`;
        return;
    }

    container.innerHTML = contacts.map(c => `
        <div class="contact-card">
            <h3>${c.first_name} ${c.last_name}</h3>
            <div class="contact-info">
                <span>📧 ${c.email}</span>
                <span>📞 ${c.phone}</span>
            </div>
            <div class="contact-actions">
                <button onclick="editContact(${JSON.stringify(c).replace(/"/g, '&quot;')})" class="secondary" style="padding: 0.5rem 1rem; font-size: 0.8rem;">Edit</button>
                <button onclick="deleteContact(${c.id})" class="danger" style="padding: 0.5rem 1rem; font-size: 0.8rem;">Delete</button>
            </div>
        </div>
    `).join('');
}

function openModal(isEdit = false) {
    const modal = document.getElementById('contactModal');
    document.getElementById('modalTitle').innerText = isEdit ? 'Edit Contact' : 'Add New Contact';
    if (!isEdit) {
        document.getElementById('contactForm').reset();
        document.getElementById('contactId').value = '';
    }
    modal.style.display = 'flex';
}

function closeModal() {
    document.getElementById('contactModal').style.display = 'none';
}

function editContact(contact) {
    document.getElementById('contactId').value = contact.id;
    document.getElementById('firstName').value = contact.first_name;
    document.getElementById('lastName').value = contact.last_name;
    document.getElementById('email').value = contact.email;
    document.getElementById('phone').value = contact.phone;
    openModal(true);
}

async function deleteContact(id) {
    if (!confirm('Are you sure you want to delete this contact?')) return;

    try {
        const response = await fetch(`/api/contacts/${id}`, { method: 'DELETE' });
        const result = await response.json();
        if (response.ok) {
            showToast(result.message, 'success');
            loadContacts();
        }
    } catch (error) {
        showToast('Error deleting contact', 'error');
    }
}

function showToast(message, type) {
    const toast = document.getElementById('toast');
    toast.innerText = message;
    toast.className = `toast show ${type}`;
    setTimeout(() => {
        toast.className = 'toast';
    }, 3000);
}
