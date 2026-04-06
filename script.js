async function carregarDados(){
    try{
		const response = await fetch('http://127.0.0.1:8000/api/perfil');
		const dados = await response.json();
		
        // Preenchendo o HTML		
		document.getElementById('nome').innerText = dados.nome;
		document.getElementById('objetivo').innerText = dados.objetivo;
		document.getElementById('escolaridade').innerText = dados.escolaridade;
		document.getElementById('experincia').innerText = dados.experiencia;
		
		const lista = document.getElementById('lista-projetos');
		dados.projetos.forEach(projeto => {
			const li = document.createElement('li');
			li.innerHTML = '<strong>${projeto.nome}:</strong> ${projeto.descricao}';
			lista.appendChild(li);
		});
	} catch (error) {
		console.error("Erro ao buscar dados da API:", error);
	}
}
