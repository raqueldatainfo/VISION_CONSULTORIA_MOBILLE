function connectRealtimeAccesses() {
    try {
        const socket = new WebSocket('ws://localhost:8000/ws/acesso/');
        socket.addEventListener('open', () => showToast('Conectado ao WebSocket de acessos.', 'info'));
        socket.addEventListener('message', event => {
            const payload = JSON.parse(event.data);
            if (payload.type === 'access.update') {
                showToast(`Novo acesso registrado: ${payload.user}`, 'info');
            }
        });
        socket.addEventListener('close', () => showToast('Conexão WebSocket encerrada.', 'warning'));
        socket.addEventListener('error', () => showToast('WebSocket indisponível.', 'warning'));
        return socket;
    } catch (error) {
        showToast('Falha ao iniciar WebSocket.', 'warning');
        return null;
    }
}

if (window.location.pathname.includes('acesso.html')) {
    connectRealtimeAccesses();
}
