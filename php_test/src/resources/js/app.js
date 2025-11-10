import './bootstrap';
import { createApp } from 'vue';
import { createPinia } from 'pinia';
import VehiculosApp from './components/VehiculosApp.vue';

// Crear la aplicación Vue solo si el elemento existe
const appElement = document.getElementById('app');
if (appElement) {
  const app = createApp(VehiculosApp);
  const pinia = createPinia();

  app.use(pinia);
  app.mount('#app');
}
