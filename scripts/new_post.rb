#!/usr/bin/env ruby
# frozen_string_literal: true

require 'date'
require 'fileutils'
require 'optparse'
require 'time'

options = { date: Date.today.iso8601, content_dir: File.expand_path('../content', __dir__) }
OptionParser.new do |parser|
  parser.banner = 'Uso: ruby scripts/new_post.rb "Título em português" [opções]'
  parser.on('--pdf FILE', 'Anexa um PDF ao artigo') { |v| options[:pdf] = v }
  parser.on('--date DATE', 'Data YYYY-MM-DD (padrão: hoje)') { |v| options[:date] = v }
  parser.on('--slug SLUG', 'Slug em português') { |v| options[:slug] = v }
  parser.on('--english-title TITLE', 'Cria também index.en.md com este título') { |v| options[:english_title] = v }
  parser.on('--english-slug SLUG', 'Slug em inglês') { |v| options[:english_slug] = v }
  parser.on('--content-dir DIR', 'Diretório de conteúdo (para testes)') { |v| options[:content_dir] = File.expand_path(v) }
end.parse!

title = ARGV.shift
abort('Informe o título em português.') unless title && !title.strip.empty?
abort('Argumentos extras não reconhecidos.') unless ARGV.empty?
date = Date.iso8601(options[:date])
slugify = lambda do |value|
  value.downcase.unicode_normalize(:nfkd).gsub(/\p{Mn}/, '').gsub(/[^a-z0-9]+/, '-').gsub(/\A-+|-+\z/, '')
end
slug = options[:slug] || slugify.call(title)
abort('Slug inválido.') unless slug.match?(/\A[a-z0-9]+(?:-[a-z0-9]+)*\z/)
key = slug
directory = File.join(options[:content_dir], date.strftime('%Y/%m/%d'), slug)
abort("O artigo já existe: #{directory}") if File.exist?(directory)
if options[:pdf]
  pdf = options[:pdf]
  abort('Informe um PDF legível.') unless File.file?(pdf) && File.readable?(pdf) && File.binread(pdf, 5) == '%PDF-'
end
english_slug = options[:english_slug] || slugify.call(options[:english_title]) if options[:english_title]
abort('Slug inglês inválido.') if english_slug && !english_slug.match?(/\A[a-z0-9]+(?:-[a-z0-9]+)*\z/)
FileUtils.mkdir_p(File.dirname(directory))
Dir.mkdir(directory)
FileUtils.copy_file(pdf, File.join(directory, 'material.pdf')) if pdf

front = lambda do |post_title, post_slug|
  <<~TOML
    +++
    title = "#{post_title.gsub('"', '\\"')}"
    slug = "#{post_slug}"
    type = "posts"
    date = "#{date.iso8601}T09:00:00-03:00"
    draft = true
    translationKey = "#{key}"
    description = ""
    categories = []
    tags = []
    +++

    Escreva aqui o artigo.
  TOML
end
File.write(File.join(directory, 'index.md'), front.call(title, slug) + (pdf ? "\n[Baixar material em PDF](material.pdf)\n" : ''))
if options[:english_title]
  File.write(File.join(directory, 'index.en.md'), front.call(options[:english_title], english_slug) + (pdf ? "\n[Download the PDF](../../pt/#{slug}/material.pdf)\n" : ''))
end
puts "Artigo criado em #{directory}"
puts 'Lembre-se de preencher description, categories e tags; mantenha draft = true até revisar.'
