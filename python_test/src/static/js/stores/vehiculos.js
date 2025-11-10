import { ref, reactive } from 'vue';
import { defineStore } from 'pinia';
import axios from 'axios';
import { useNotificationStore } from './notifications';

const API_URL = 'http://localhost:8001/api';

export const useVehiculosStore = defineStore('vehiculos', () => {
  const vehiculos = ref([]);
  const loading = ref(false);
  const error = ref(null);
  const editingId = ref(null);
  const form = ref({
    modelo: '',
    marca: '',
    numero_puertas: 4,
    color: ''
  });
  const selectedPropietario = reactive({});

  const notificationStore = useNotificationStore();

  const fetchVehiculos = async () => {
    loading.value = true;
    error.value = null;
    try {
      const response = await axios.get(`${API_URL}/vehiculos/`);
      vehiculos.value = response.data.results || response.data;
    } catch (err) {
      error.value = 'Error al cargar los vehículos';
      notificationStore.show(error.value, 'error');
    } finally {
      loading.value = false;
    }
  };

  const saveVehiculo = async () => {
    if (!form.value.modelo.trim() || !form.value.marca ||
      !form.value.numero_puertas || !form.value.color.trim()) {
      error.value = 'Todos los campos son requeridos';
      return;
    }

    loading.value = true;
    error.value = null;
    try {
      const data = {
        modelo: form.value.modelo,
        marca: parseInt(form.value.marca),
        numero_puertas: parseInt(form.value.numero_puertas),
        color: form.value.color
      };

      if (editingId.value) {
        await axios.put(`${API_URL}/vehiculos/${editingId.value}/`, data);
        notificationStore.show('Vehículo actualizado exitosamente', 'success');
      } else {
        await axios.post(`${API_URL}/vehiculos/`, data);
        notificationStore.show('Vehículo creado exitosamente', 'success');
      }
      await fetchVehiculos();
      resetForm();
    } catch (err) {
      error.value = 'Error al guardar el vehículo';
      notificationStore.show(error.value, 'error');
    } finally {
      loading.value = false;
    }
  };

  const editVehiculo = (vehiculo) => {
    editingId.value = vehiculo.id;
    form.value = {
      modelo: vehiculo.modelo,
      marca: vehiculo.marca,
      numero_puertas: vehiculo.numero_puertas,
      color: vehiculo.color
    };
  };

  const deleteVehiculo = async (id) => {
    if (!confirm('¿Está seguro de eliminar este vehículo?')) return;

    loading.value = true;
    try {
      await axios.delete(`${API_URL}/vehiculos/${id}/`);
      notificationStore.show('Vehículo eliminado exitosamente', 'success');
      await fetchVehiculos();
    } catch (err) {
      const errorMsg = 'Error al eliminar el vehículo';
      notificationStore.show(errorMsg, 'error');
    } finally {
      loading.value = false;
    }
  };

  const addPropietario = async (vehiculoId, personaId) => {
    if (!personaId) {
      notificationStore.show('Debe seleccionar un propietario', 'error');
      return;
    }

    loading.value = true;
    try {
      await axios.post(`${API_URL}/vehiculos/${vehiculoId}/add_propietario/`, {
        persona_id: parseInt(personaId)
      });
      notificationStore.show('Propietario agregado exitosamente', 'success');
      selectedPropietario[vehiculoId] = '';
      await fetchVehiculos();
    } catch (err) {
      const errorMsg = err.response?.data?.error || 'Error al agregar propietario';
      notificationStore.show(errorMsg, 'error');
    } finally {
      loading.value = false;
    }
  };

  const removePropietario = async (vehiculoId, personaId) => {
    if (!confirm('¿Está seguro de remover este propietario?')) return;

    loading.value = true;
    try {
      await axios.delete(`${API_URL}/vehiculos/${vehiculoId}/remove_propietario/${personaId}/`);
      notificationStore.show('Propietario removido exitosamente', 'success');
      await fetchVehiculos();
    } catch (err) {
      const errorMsg = err.response?.data?.error || 'Error al remover propietario';
      notificationStore.show(errorMsg, 'error');
    } finally {
      loading.value = false;
    }
  };

  const resetForm = () => {
    editingId.value = null;
    form.value = {
      modelo: '',
      marca: '',
      numero_puertas: 4,
      color: ''
    };
    error.value = null;
  };

  return {
    vehiculos,
    loading,
    error,
    editingId,
    form,
    selectedPropietario,
    fetchVehiculos,
    saveVehiculo,
    editVehiculo,
    deleteVehiculo,
    addPropietario,
    removePropietario,
    resetForm
  };
});
