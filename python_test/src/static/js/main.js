import { createApp } from 'vue';
import { createPinia } from 'pinia';
import VehiculosApp from './components/VehiculosApp.vue';
import '/static/css/app.css';

const app = createApp(VehiculosApp);
app.use(createPinia());
app.mount('#app');
