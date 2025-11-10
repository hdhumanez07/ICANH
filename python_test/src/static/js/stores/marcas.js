import { ref } from 'vue';
import { defineStore } from 'pinia';
import axios from 'axios';
import { useNotificationStore } from './notifications';

const API_URL = 'http://localhost:8001/api';

export const useMarcasStore = defineStore('marcas', () => {
  const marcas = ref([]);
  const loading = ref(false);
  const error = ref(null);
  const editingId = ref(null);
  const form = ref({
    nombre_marca: '',
    pais: ''
  });

  const notificationStore = useNotificationStore();

  const fetchMarcas = async () => {
    loading.value = true;
    error.value = null;
    try {
      const response = await axios.get(`${API_URL}/marcas/`);
      marcas.value = response.data.results || response.data;
    } catch (err) {
      error.value = 'Error al cargar las marcas';
      notificationStore.show(error.value, 'error');
    } finally {
      loading.value = false;
    }
  };

  const saveMarca = async () => {
    if (!form.value.nombre_marca.trim() || !form.value.pais.trim()) {
      error.value = 'Todos los campos son requeridos';
      notificationStore.show(error.value, 'error');
      return;
    }

    loading.value = true;
    error.value = null;
    try {
      if (editingId.value) {
        await axios.put(`${API_URL}/marcas/${editingId.value}/`, form.value);
        notificationStore.show('Marca actualizada exitosamente', 'success');
      } else {
        await axios.post(`${API_URL}/marcas/`, form.value);
        notificationStore.show('Marca creada exitosamente', 'success');
      }
      await fetchMarcas();
      resetForm();
    } catch (err) {
      error.value = err.response?.data?.nombre_marca?.[0] || 'Error al guardar la marca';
      notificationStore.show(error.value, 'error');
    } finally {
      loading.value = false;
    }
  };

  const editMarca = (marca) => {
    editingId.value = marca.id;
    form.value = { nombre_marca: marca.nombre_marca };
  };

  const deleteMarca = async (id) => {
    if (!confirm('¿Está seguro de eliminar esta marca?')) return;

    loading.value = true;
    try {
      await axios.delete(`${API_URL}/marcas/${id}/`);
      notificationStore.show('Marca eliminada exitosamente', 'success');
      await fetchMarcas();
    } catch (err) {
      const errorMsg = 'Error al eliminar la marca';
      notificationStore.show(errorMsg, 'error');
    } finally {
      loading.value = false;
    }
  };

  const resetForm = () => {
    editingId.value = null;
    form.value = { nombre_marca: '', pais: '' };
    error.value = null;
  };

  return {
    marcas,
    loading,
    error,
    editingId,
    form,
    fetchMarcas,
    saveMarca,
    editMarca,
    deleteMarca,
    resetForm
  };
});
