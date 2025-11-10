import { defineStore } from 'pinia';
import { ref } from 'vue';
import axios from 'axios';
import { useNotificationStore } from './notifications';

export const usePersonasStore = defineStore('personas', () => {
  const personas = ref([]);
  const loading = ref(false);
  const error = ref('');
  const editingId = ref(null);
  const form = ref({ nombre: '', cedula: '' });

  const notificationStore = useNotificationStore();

  const loadPersonas = async () => {
    try {
      const response = await axios.get('/api/personas');
      personas.value = response.data.data;
    } catch (err) {
      notificationStore.show('Error al cargar personas', 'error');
    }
  };

  const savePersona = async () => {
    error.value = '';
    loading.value = true;
    try {
      if (editingId.value) {
        await axios.put(`/api/personas/${editingId.value}`, form.value);
        notificationStore.show('Persona actualizada exitosamente', 'success');
      } else {
        await axios.post('/api/personas', form.value);
        notificationStore.show('Persona creada exitosamente', 'success');
      }
      resetForm();
      await loadPersonas();
    } catch (err) {
      error.value = err.response?.data?.message || 'Error al guardar persona';
      notificationStore.show(error.value, 'error');
    } finally {
      loading.value = false;
    }
  };

  const editPersona = (persona) => {
    form.value = { nombre: persona.nombre, cedula: persona.cedula };
    editingId.value = persona.id;
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const deletePersona = async (id) => {
    if (!confirm('¿Está seguro de eliminar esta persona?')) return;
    loading.value = true;
    try {
      await axios.delete(`/api/personas/${id}`);
      notificationStore.show('Persona eliminada exitosamente', 'success');
      await loadPersonas();
    } catch (err) {
      notificationStore.show('Error al eliminar persona', 'error');
    } finally {
      loading.value = false;
    }
  };

  const resetForm = () => {
    form.value = { nombre: '', cedula: '' };
    editingId.value = null;
    error.value = '';
  };

  return {
    personas,
    loading,
    error,
    editingId,
    form,
    loadPersonas,
    savePersona,
    editPersona,
    deletePersona,
    resetForm
  };
});
