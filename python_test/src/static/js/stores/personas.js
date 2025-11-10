import { ref } from 'vue';
import { defineStore } from 'pinia';
import axios from 'axios';
import { useNotificationStore } from './notifications';

const API_URL = 'http://localhost:8001/api';

export const usePersonasStore = defineStore('personas', () => {
  const personas = ref([]);
  const loading = ref(false);
  const error = ref(null);
  const editingId = ref(null);
  const form = ref({
    nombre: '',
    cedula: ''
  });

  const notificationStore = useNotificationStore();

  const fetchPersonas = async () => {
    loading.value = true;
    error.value = null;
    try {
      const response = await axios.get(`${API_URL}/personas/`);
      personas.value = response.data.results || response.data;
    } catch (err) {
      error.value = 'Error al cargar las personas';
      notificationStore.show(error.value, 'error');
    } finally {
      loading.value = false;
    }
  };

  const savePersona = async () => {
    if (!form.value.nombre.trim() || !form.value.cedula.trim()) {
      error.value = 'Todos los campos son requeridos';
      notificationStore.show(error.value, 'error');
      return;
    }

    loading.value = true;
    error.value = null;
    try {
      if (editingId.value) {
        await axios.put(`${API_URL}/personas/${editingId.value}/`, form.value);
        notificationStore.show('Persona actualizada exitosamente', 'success');
      } else {
        await axios.post(`${API_URL}/personas/`, form.value);
        notificationStore.show('Persona creada exitosamente', 'success');
      }
      await fetchPersonas();
      resetForm();
    } catch (err) {
      error.value = err.response?.data?.cedula?.[0] || 'Error al guardar la persona';
      notificationStore.show(error.value, 'error');
    } finally {
      loading.value = false;
    }
  };

  const editPersona = (persona) => {
    editingId.value = persona.id;
    form.value = {
      nombre: persona.nombre,
      apellido: persona.apellido,
      cedula: persona.cedula,
      telefono: persona.telefono
    };
  };

  const deletePersona = async (id) => {
    if (!confirm('¿Está seguro de eliminar esta persona?')) return;

    loading.value = true;
    try {
      await axios.delete(`${API_URL}/personas/${id}/`);
      notificationStore.show('Persona eliminada exitosamente', 'success');
      await fetchPersonas();
    } catch (err) {
      const errorMsg = 'Error al eliminar la persona';
      notificationStore.show(errorMsg, 'error');
    } finally {
      loading.value = false;
    }
  };

  const resetForm = () => {
    editingId.value = null;
    form.value = {
      nombre: '',
      cedula: ''
    };
    error.value = null;
  };

  return {
    personas,
    loading,
    error,
    editingId,
    form,
    fetchPersonas,
    savePersona,
    editPersona,
    deletePersona,
    resetForm
  };
});
