<template>
  <div class="bg-zinc-900 border-b border-zinc-800">
    <div class="container mx-auto px-6 py-5">
      <div class="flex items-center justify-between">
        <div class="flex items-center space-x-4">
          <div class="bg-blue-600 p-3 rounded-lg">
            <i class="fas fa-car-side text-white text-3xl"></i>
          </div>
          <div>
            <h1 class="text-3xl font-bold text-zinc-50">
              Sistema de Gestión de Vehículos
            </h1>
            <p class="text-sm text-zinc-400">ICANH - API RESTful con Vue.js + Laravel - Presentado por Heyner Humanez
              Almanza</p>
          </div>
        </div>
        <div class="flex space-x-2">
          <button v-for="tab in tabs" :key="tab.id" @click="$emit('change-tab', tab.id)" :class="tabClass(tab.id)"
            class="px-5 py-2.5 rounded-lg transition-all duration-200 font-medium text-sm">
            <i :class="`fas ${tab.icon} mr-2`"></i>{{ tab.label }}
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
const props = defineProps({
  activeTab: {
    type: String,
    required: true
  }
});

defineEmits(['change-tab']);

const tabs = [
  { id: 'marcas', label: 'Marcas', icon: 'fa-tags' },
  { id: 'personas', label: 'Personas', icon: 'fa-users' },
  { id: 'vehiculos', label: 'Vehículos', icon: 'fa-car' }
];

const tabClass = (tab) => {
  return props.activeTab === tab
    ? 'bg-blue-600 text-white shadow-lg shadow-blue-600/50'
    : 'bg-zinc-800 text-zinc-300 hover:bg-zinc-750 hover:text-zinc-100 border border-zinc-700';
};
</script>
