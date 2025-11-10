<?php

namespace App\Http\Requests;

use Illuminate\Foundation\Http\FormRequest;
use Illuminate\Validation\Rule;

class UpdateMarcaVehiculoRequest extends FormRequest
{
  /**
   * Determine if the user is authorized to make this request.
   */
  public function authorize(): bool
  {
    return true;
  }

  /**
   * Get the validation rules that apply to the request.
   *
   * @return array<string, \Illuminate\Contracts\Validation\ValidationRule|array<mixed>|string>
   */
  public function rules(): array
  {
    $marcaId = $this->route('marca_vehiculo');

    return [
      'nombre_marca' => [
        'sometimes',
        'required',
        'string',
        'max:255',
        Rule::unique('marca_vehiculos', 'nombre_marca')->ignore($marcaId),
      ],
      'pais' => 'sometimes|required|string|max:255',
    ];
  }

  /**
   * Get custom messages for validator errors.
   */
  public function messages(): array
  {
    return [
      'nombre_marca.required' => 'El nombre de la marca es obligatorio.',
      'nombre_marca.unique' => 'Esta marca ya existe.',
      'pais.required' => 'El país es obligatorio.',
    ];
  }
}
