

console.log('WordMaster MVP загружен');

function showMessage(message, type = 'info') {
    const colors = {
        success: '#10b981',
        error: '#ef4444',
        info: '#4f46e5'
    };


    const toast = document.createElement('div');
    toast.textContent = message;
    toast.style.cssText = `
        position: fixed;
        bottom: 80px;
        left: 20px;
        right: 20px;
        max-width: 560px;
        margin: 0 auto;
        background: ${colors[type]};
        color: white;
        padding: 12px 20px;
        border-radius: 12px;
        text-align: center;
        z-index: 1000;
        animation: fadeInUp 0.3s ease;
    `;

    document.body.appendChild(toast);

    setTimeout(() => {
        toast.remove();
    }, 3000);
}


if (!document.querySelector('#toast-styles')) {
    const style = document.createElement('style');
    style.id = 'toast-styles';
    style.textContent = `
        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
    `;
    document.head.appendChild(style);
}