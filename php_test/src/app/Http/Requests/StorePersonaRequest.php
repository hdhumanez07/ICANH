<?php

namespace App\Http\Requests;

use Illuminate\Foundation\Http\FormRequest;

class StorePersonaRequest extends FormRequest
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
    return [
      'nombre' => 'required|string|max:255',
      'cedula' => 'required|string|max:255|unique:personas,cedula',
    ];
  }

  /**
   * Get custom messages for validator errors.
   */
  public function messages(): array
  {
    return [
      'nombre.required' => 'El nombre es obligatorio.',
      'cedula.required' => 'La cédula es obligatoria.',
      'cedula.unique' => 'Esta cédula ya está registrada.',
    ];
  }
}
