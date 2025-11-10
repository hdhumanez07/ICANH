<template>
  <div class="space-y-6 animate-fade-in">
    <div class="bg-zinc-900 rounded-lg border border-zinc-800 p-6">
      <h2 class="text-2xl font-semibold text-zinc-50 mb-6 flex items-center">
        <span class="bg-cyan-600 p-2.5 rounded-lg mr-3">
          <i class="fas fa-car text-white text-lg"></i>
        </span>
        Gestión de Vehículos
      </h2>

      <!-- Formulario -->
      <div class="bg-zinc-800 rounded-lg p-5 mb-6 border border-zinc-700">
        <h3 class="text-lg font-medium mb-4 text-zinc-100">
          <i class="fas fa-car-side mr-2"></i>{{ editingId ? 'Editar Vehículo' : 'Nuevo Vehículo' }}
        </h3>
        <div class="grid grid-cols-1 md:grid-cols-5 gap-3">
          <input v-model="form.modelo" type="text" placeholder="Modelo"
            class="px-3 py-2 bg-zinc-900 border border-zinc-700 rounded-md text-zinc-100 placeholder-zinc-500 focus:outline-none focus:ring-2 focus:ring-cyan-500 focus:border-transparent transition-all text-sm">
          <select v-model="form.marca_id"
            class="px-3 py-2 bg-zinc-900 border border-zinc-700 rounded-md text-zinc-100 focus:outline-none focus:ring-2 focus:ring-cyan-500 focus:border-transparent transition-all text-sm">
            <option value="" class="bg-zinc-900">Seleccionar marca</option>
            <option v-for="marca in marcas" :key="marca.id" :value="marca.id" class="bg-zinc-900">{{ marca.nombre_marca
            }}</option>
          </select>
          <input v-model.number="form.numero_puertas" type="number" placeholder="Nº Puertas" min="1"
            class="px-3 py-2 bg-zinc-900 border border-zinc-700 rounded-md text-zinc-100 placeholder-zinc-500 focus:outline-none focus:ring-2 focus:ring-cyan-500 focus:border-transparent transition-all text-sm">
          <input v-model="form.color" type="text" placeholder="Color"
            class="px-3 py-2 bg-zinc-900 border border-zinc-700 rounded-md text-zinc-100 placeholder-zinc-500 focus:outline-none focus:ring-2 focus:ring-cyan-500 focus:border-transparent transition-all text-sm">
          <div class="flex space-x-2">
            <button @click="saveVehiculo"
              class="flex-1 bg-cyan-600 hover:bg-cyan-700 text-white px-4 py-2 rounded-md transition-all font-medium text-sm shadow-lg shadow-cyan-600/20">
              <i class="fas fa-save mr-2"></i>{{ editingId ? 'Actualizar' : 'Guardar' }}
            </button>
            <button v-if="editingId" @click="resetForm"
              class="bg-zinc-700 hover:bg-zinc-600 text-zinc-200 px-3 py-2 rounded-md transition-all">
              <i class="fas fa-times"></i>
            </button>
          </div>
        </div>
        <div v-if="error" class="mt-3 p-3 bg-red-950/50 border border-red-900 text-red-400 rounded-md text-sm">
          <i class="fas fa-exclamation-triangle mr-2"></i>{{ error }}
        </div>
      </div>

      <!-- Lista -->
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        <div v-for="vehiculo in vehiculos" :key="vehiculo.id"
          class="bg-zinc-800 rounded-lg p-5 border border-zinc-700 hover:border-zinc-600 transition-all duration-200">
          <div class="flex justify-between items-start mb-3">
            <div class="flex-1">
              <h4 class="text-lg font-semibold text-zinc-100 mb-1">{{ vehiculo.modelo }}</h4>
              <p class="text-zinc-400 flex items-center mb-2 text-sm">
                <i class="fas fa-tags text-cyan-500 mr-2"></i>
                {{ vehiculo.marca ? vehiculo.marca.nombre_marca : 'N/A' }}
              </p>
            </div>
            <div class="flex space-x-1.5">
              <button @click="editVehiculo(vehiculo)"
                class="bg-zinc-700 hover:bg-blue-600 text-zinc-300 hover:text-white p-2 rounded-md transition-all">
                <i class="fas fa-edit text-sm"></i>
              </button>
              <button @click="deleteVehiculo(vehiculo.id)"
                class="bg-zinc-700 hover:bg-red-600 text-zinc-300 hover:text-white p-2 rounded-md transition-all">
                <i class="fas fa-trash text-sm"></i>
              </button>
            </div>
          </div>
          <div class="space-y-1.5 text-sm text-zinc-400 mb-3">
            <p class="flex items-center">
              <i class="fas fa-door-open text-zinc-600 mr-2 w-4"></i>
              {{ vehiculo.numero_puertas }} puertas
            </p>
            <p class="flex items-center">
              <i class="fas fa-palette text-zinc-600 mr-2 w-4"></i>
              {{ vehiculo.color }}
            </p>
          </div>

          <!-- Gestión de Propietarios -->
          <div class="mt-4 pt-4 border-t border-zinc-700">
            <p class="text-sm font-medium text-zinc-300 mb-3 flex items-center">
              <i class="fas fa-user-tie text-purple-500 mr-2"></i>
              Propietarios ({{ vehiculo.propietarios ? vehiculo.propietarios.length : 0 }})
            </p>
            <div class="space-y-2 max-h-40 overflow-y-auto propietarios-scroll">
              <div v-for="prop in vehiculo.propietarios" :key="prop.id"
                class="flex justify-between items-center bg-zinc-900 rounded-md px-3 py-2 text-xs border border-zinc-700">
                <span class="font-medium text-zinc-300">{{ prop.nombre }}</span>
                <button @click="removePropietario(vehiculo.id, prop.id)"
                  class="text-red-500 hover:text-red-400 hover:bg-red-950 p-1 rounded transition">
                  <i class="fas fa-times"></i>
                </button>
              </div>
              <div class="flex space-x-2 mt-3">
                <select v-model="selectedPropietario[vehiculo.id]"
                  class="flex-1 text-xs px-3 py-2 bg-zinc-900 border border-zinc-700 rounded-md text-zinc-100 focus:outline-none focus:ring-2 focus:ring-purple-500 focus:border-transparent">
                  <option value="" class="bg-zinc-900">+ Agregar propietario</option>
                  <option v-for="persona in personas" :key="persona.id" :value="persona.id" class="bg-zinc-900">{{
                    persona.nombre }}</option>
                </select>
                <button @click="handleAddPropietario(vehiculo.id)"
                  class="bg-purple-600 hover:bg-purple-700 text-white px-4 py-2 rounded-md text-xs font-medium shadow-lg shadow-purple-600/20 transition-all">
                  <i class="fas fa-plus"></i>
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { storeToRefs } from 'pinia';
import { useVehiculosStore } from '../stores/vehiculos';
import { useMarcasStore } from '../stores/marcas';
import { usePersonasStore } from '../stores/personas';

const vehiculosStore = useVehiculosStore();
const marcasStore = useMarcasStore();
const personasStore = usePersonasStore();

const { vehiculos, loading, error, editingId, form, selectedPropietario } = storeToRefs(vehiculosStore);
const { marcas } = storeToRefs(marcasStore);
const { personas } = storeToRefs(personasStore);

const { saveVehiculo, editVehiculo, deleteVehiculo, addPropietario, removePropietario, resetForm } = vehiculosStore;

const handleAddPropietario = (vehiculoId) => {
  const personaId = selectedPropietario.value[vehiculoId];
  addPropietario(vehiculoId, personaId);
};
</script>

<style scoped>
@keyframes fade-in {
  from {
    opacity: 0;
    transform: translateY(20px);
  }

  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.animate-fade-in {
  animation: fade-in 0.5s ease-out;
}

/* Scrollbar oscuro para propietarios */
.propietarios-scroll {
  scrollbar-width: thin;
  scrollbar-color: #3f3f46 #18181b;
}

.propietarios-scroll::-webkit-scrollbar {
  width: 6px;
}

.propietarios-scroll::-webkit-scrollbar-track {
  background: #18181b;
  border-radius: 3px;
}

.propietarios-scroll::-webkit-scrollbar-thumb {
  background: #3f3f46;
  border-radius: 3px;
}

.propietarios-scroll::-webkit-scrollbar-thumb:hover {
  background: #52525b;
}
</style>
