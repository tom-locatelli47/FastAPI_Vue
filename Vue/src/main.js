import './assets/main.css'

import { createApp } from 'vue'
import { createPinia } from 'pinia'

import App from './App.vue'
import router from './router'
import './plugins/axios.js' //pasta que criamaos para configurar o axios

const app = createApp(App)

app.use(createPinia())
app.use(router)

app.mount('#app')
