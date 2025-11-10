import { defineStore } from 'pinia';
import { ref } from 'vue';
import axios from 'axios';
import { useNotificationStore } from './notifications';

export const useMarcasStore = defineStore('marcas', () => {
  const marcas = ref([]);
  const loading = ref(false);
  const error = ref('');
  const editingId = ref(null);
  const form = ref({ nombre_marca: '', pais: '' });

  const notificationStore = useNotificationStore();

  const loadMarcas = async () => {
    try {
      const response = await axios.get('/api/marcas');
      marcas.value = response.data.data;
    } catch (err) {
      notificationStore.show('Error al cargar marcas', 'error');
    }
  };

  const saveMarca = async () => {
    error.value = '';
    loading.value = true;
    try {
      if (editingId.value) {
        await axios.put(`/api/marcas/${editingId.value}`, form.value);
        notificationStore.show('Marca actualizada exitosamente', 'success');
      } else {
        await axios.post('/api/marcas', form.value);
        notificationStore.show('Marca creada exitosamente', 'success');
      }
      resetForm();
      await loadMarcas();
    } catch (err) {
      error.value = err.response?.data?.message || 'Error al guardar marca';
      notificationStore.show(error.value, 'error');
    } finally {
      loading.value = false;
    }
  };

  const editMarca = (marca) => {
    form.value = { nombre_marca: marca.nombre_marca, pais: marca.pais };
    editingId.value = marca.id;
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const deleteMarca = async (id) => {
    if (!confirm('¿Está seguro de eliminar esta marca?')) return;
    loading.value = true;
    try {
      await axios.delete(`/api/marcas/${id}`);
      notificationStore.show('Marca eliminada exitosamente', 'success');
      await loadMarcas();
    } catch (err) {
      notificationStore.show('Error al eliminar marca', 'error');
    } finally {
      loading.value = false;
    }
  };

  const resetForm = () => {
    form.value = { nombre_marca: '', pais: '' };
    editingId.value = null;
    error.value = '';
  };

  return {
    marcas,
    loading,
    error,
    editingId,
    form,
    loadMarcas,
    saveMarca,
    editMarca,
    deleteMarca,
    resetForm
  };
});
