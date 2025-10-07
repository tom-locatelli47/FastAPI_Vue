<script setup>

import axios from 'axios'
import { ref, reactive } from 'vue'

const produtos = ref([])
const novo_produto = reactive({
  nome: '',
  preco: 0
})

async function buscarProdutos() {
  //async para poder usar o await que é para esperara a resposta
  const response = await axios.get('/produtos')
  produtos.value = response.data
}

async function adicionarProduto() {
  await axios.post('/produtos/', novo_produto)
  novo_produto.nome = ''
  novo_produto.preco = 0
  buscarProdutos()
}

</script>

<template>
  <body>
    <h1>Listagem de Produto</h1>
    <ul>
      <li v-for="produto in produtos" :key="produto.id">{{ produto.nome }}</li>
    </ul>
    <button @click="buscarProdutos">Buscar Produtos</button>
    <h1>Adicionar Produto</h1>
    <form>
      <input v-model ="novo_produto.nome" placeholder="Nome do Produto" />
      <input v-model.number="novo_produto.preco" type="number" placeholder="Preço do Produto" />
      <button @click.prevent="adicionarProduto">Adicionar Produto</button>
    </form>
  </body>
</template>

<style scoped>
body {
  background-color: back;
}

button {
  margin-top: 20px;
  margin: 10px;
  padding: 10px 20px;
  background-color: #42b983;
  border-radius: 10px;
}

input {
  margin: 10px;
  padding: 10px;
  border-radius: 10px;
}

h1
{
  color: #bd28c8;
  margin: 5px
}
</style>
